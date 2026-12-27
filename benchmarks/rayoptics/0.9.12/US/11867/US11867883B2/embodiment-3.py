"""US11867883B2/embodiment-3: miniature camera lens, 6 elements, 3.715 mm, f/2.28. RayOptics
0.9.12.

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
EPD = 3.715 / 2.28
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.325, 0.455, (1.5444, 55.82)),
    (7.198, 0.08, None),
    (-57.874, 0.22, (1.67, 19.39)),
    (5.069, 0.24, None),  # 5
    (4.988, 0.23, (1.5444, 55.82)),
    (3.975, 0.185, None),
    (2.882, 0.23, (1.6153, 25.94)),
    (2.928, 0.4, None),
    (12.081, 0.35, (1.5444, 55.82)),  # 10
    (-3.147, 0.432, None),
    (5.524, 0.47, (1.5346, 55.69)),
    (1.225, 0.2, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.548, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.0529, 4.5464e-02, 4.1076e-02, -3.6574e-01, 1.568e+00, -3.9864e+00, 4.4596e+00, 1.7749e-01, -5.0448e+00, 3.0981e+00),
    3: (26.214, -9.094e-02, 2.8163e-01, -2.3786e+00, 1.4043e+01, -5.218e+01, 1.1805e+02, -1.5874e+02, 1.1551e+02, -3.4793e+01),
    4: (1.1843, -3.3029e-03, 2.3205e-01, -2.4009e-01, 1.215e+00, -7.4586e+00, 2.3698e+01, -3.8911e+01, 3.1632e+01, -9.969e+00),
    5: (25.608, -4.7833e-03, 4.9031e-01, -2.3416e+00, 1.039e+01, -3.0654e+01, 5.7449e+01, -6.4244e+01, 3.9256e+01, -1.024e+01),
    6: (-36.57, -1.8072e-01, 2.3937e-01, -7.9723e-01, 1.0932e+00, -3.0422e+00, 1.4214e+01, -3.53e+01, 4.1217e+01, -1.7929e+01),
    7: (-16.638, -2.8667e-01, 6.9268e-01, -2.019e+00, 3.2147e+00, -2.231e+00, -2.9958e+00, 8.6257e+00, -8.1873e+00, 3.1183e+00),
    8: (7.1645, -4.9316e-01, 5.243e-01, -6.9663e-01, 1.4656e+00, -6.009e+00, 1.4804e+01, -2.0167e+01, 1.4011e+01, -3.9117e+00),
    9: (2.3602, -4.0298e-01, 2.0391e-01, 5.6315e-01, -2.6587e+00, 5.2217e+00, -5.7936e+00, 3.5979e+00, -1.1091e+00, 1.2177e-01),
    10: (-98.228, 7.8765e-03, -5.1513e-01, 1.8209e+00, -3.7635e+00, 4.5568e+00, -3.48e+00, 1.6399e+00, -4.2502e-01, 4.5369e-02),
    11: (-8.0644, -2.8729e-02, -1.652e-01, 8.4365e-01, -1.4366e+00, 1.2148e+00, -5.7426e-01, 1.5429e-01, -2.1903e-02, 1.2588e-03),
    12: (-99.403, -5.4676e-01, 5.9708e-01, -3.7607e-01, 1.5523e-01, -4.2894e-02, 7.8689e-03, -9.21e-04, 6.2353e-05, -1.8608e-06),
    13: (-8.5951, -2.2081e-01, 1.9196e-01, -1.1582e-01, 4.7427e-02, -1.3129e-02, 2.3929e-03, -2.7429e-04, 1.7975e-05, -5.1536e-07),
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
