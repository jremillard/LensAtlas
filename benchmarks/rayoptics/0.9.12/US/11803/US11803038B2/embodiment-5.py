"""US11803038B2/embodiment-5: miniature camera lens, 6 elements, 6.432 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.432 / 2.6
HALF_FIELD = 16.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.409, None),  # 1: stop
    (1.958, 1.331, (1.5444, 55.82)),
    (-12.55, 0.112, None),
    (31.82, 0.245, (1.67, 19.39)),
    (3.528, 1.282, None),  # 5
    (-6.863, 0.179, (1.5346, 55.69)),
    (-240.765, 0.154, None),
    (1.573, 0.15, (1.5346, 55.69)),
    (1.556, 0.599, None),
    (-4.119, 0.675, (1.67, 19.39)),  # 10
    (-1.778, 0.03, None),
    (-2.014, 0.239, (1.5346, 55.69)),
    (50.381, 0.207, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.673, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.34047, 6.7788e-03, -1.2277e-02, 1.943e-02, -1.7335e-02, 9.6596e-03, -3.4322e-03, 7.3023e-04, -6.8651e-05, 8.0638e-07),
    3: (22.386, -4.9036e-06, -1.4715e-03, 6.933e-03, -1.8553e-03, -1.7392e-03, 1.0114e-03, -1.1826e-04, 4.1545e-04, -6.394e-05),
    4: (99.0, -1.6963e-02, 2.8429e-02, -4.4589e-02, 7.4274e-02, -7.4216e-02, 4.6822e-02, -1.6051e-02, 2.1916e-03, 3.4129e-04),
    5: (-2.7501, -2.8717e-02, 3.1259e-01, -1.0347e+00, 2.0333e+00, -2.3937e+00, 1.7315e+00, -7.5689e-01, 1.8692e-01, -1.9526e-02),
    6: (31.584, 1.5336e-01, -2.9894e-01, 9.6986e-01, -2.2724e+00, 3.3656e+00, -3.1765e+00, 1.8338e+00, -5.8819e-01, 8.0125e-02),
    7: (99.0, 4.6536e-02, 7.8393e-02, -4.3529e-01, 9.3739e-01, -1.2511e+00, 9.7721e-01, -4.3637e-01, 1.0194e-01, -9.3813e-03),
    8: (-4.598, -2.0177e-01, -2.5955e-01, 1.2996e+00, -3.4368e+00, 5.751e+00, -6.1423e+00, 4.0582e+00, -1.4935e+00, 2.3231e-01),
    9: (-14.974, 2.1047e-01, -1.5017e+00, 4.0811e+00, -7.3223e+00, 8.8409e+00, -7.011e+00, 3.495e+00, -9.8682e-01, 1.1982e-01),
    10: (9.0544, 1.063e-03, -1.7418e-01, 3.1721e-01, -3.9379e-01, 3.57e-01, -2.4183e-01, 1.1545e-01, -3.4707e-02, 4.7059e-03),
    11: (-0.32654, 2.3934e-01, -7.2584e-01, 1.0593e+00, -9.172e-01, 4.7623e-01, -1.4701e-01, 2.6896e-02, -3.2751e-03, 2.9066e-04),
    12: (-0.46853, 7.8566e-02, -5.4007e-01, 1.0308e+00, -1.0526e+00, 6.3825e-01, -2.355e-01, 5.1816e-02, -6.2302e-03, 3.1364e-04),
    13: (660.19, -2.5348e-01, 3.568e-01, -3.3596e-01, 2.0625e-01, -7.8728e-02, 1.6318e-02, -1.006e-03, -2.1025e-04, 3.0035e-05),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
opm.update_model()


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
