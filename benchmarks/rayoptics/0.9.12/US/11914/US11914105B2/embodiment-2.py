"""US11914105B2/embodiment-2: miniature camera lens, 5 elements, 2.74 mm, f/2.02. RayOptics 0.9.12.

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
EPD = 2.74 / 2.02
HALF_FIELD = 39.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.141, None),  # 1: stop
    (1.361, 0.499, (1.545, 55.81)),
    (4.511, 0.276, None),
    (3.364, 0.253, (1.661, 20.53)),
    (2.751, 0.183, None),  # 5
    (-2.607, 0.23, (1.661, 20.53)),
    (-6.442, 0.026, None),
    (32.828, 0.7, (1.545, 55.81)),
    (-0.83, 0.134, None),
    (2.454, 0.325, (1.545, 55.81)),  # 10
    (0.633, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.349, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.1588, -1.1472e-01, 5.5438e-01, -5.668e+00, 2.701e+01, -7.4069e+01, 1.0568e+02, -6.1806e+01, 0.0, 0.0),
    3: (-12.92, -1.0076e-01, -3.3175e-01, 1.1291e+00, -4.9588e+00, 1.1237e+01, -1.3801e+01, 7.2588e+00, 0.0, 0.0),
    4: (-32.748, -1.6007e-01, -9.4457e-01, 3.1833e+00, -1.4341e+01, 4.138e+01, -8.0532e+01, 1.2385e+02, -1.2281e+02, 5.3271e+01),
    5: (-66.935, 3.1205e-01, -2.3454e+00, 8.2624e+00, -2.165e+01, 3.8032e+01, -3.78e+01, 1.8548e+01, -5.7622e+00, 3.7698e+00),
    6: (3.6025, 9.2038e-02, -5.5079e-01, 3.307e-01, 1.2634e+01, -3.9381e+01, 3.6168e+01, 2.1402e+01, -5.9873e+01, 3.0205e+01),
    7: (10.0, 5.6739e-01, -4.0373e+00, 9.0434e+00, -2.8716e+00, -1.764e+01, 3.0061e+01, -2.0628e+01, 5.9326e+00, -3.7392e-01),
    8: (48.0, 8.1011e-01, -4.6584e+00, 1.1436e+01, -1.4604e+01, 8.4848e+00, 1.657e+00, -5.9465e+00, 3.6183e+00, -7.8472e-01),
    9: (-1.0024, 5.3555e-01, -6.2797e-01, -3.8086e-02, 1.3974e+00, -2.7282e+00, 3.1659e+00, -2.1472e+00, 7.6041e-01, -1.0836e-01),
    10: (-87.0, -2.6344e-01, -7.3212e-02, 1.8612e-01, -1.6652e-02, -7.1133e-02, 4.6731e-02, -1.3827e-02, 2.0864e-03, -1.3114e-04),
    11: (-4.8684, -2.6022e-01, 2.1638e-01, -1.3866e-01, 6.2224e-02, -1.8236e-02, 3.1187e-03, -2.438e-04, 1.7728e-06, 3.0017e-07),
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
