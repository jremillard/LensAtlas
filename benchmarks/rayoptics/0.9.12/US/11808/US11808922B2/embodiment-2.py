"""US11808922B2/embodiment-2: wide-angle lens, 6 elements, 2.259 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 2.259 / 2.2
HALF_FIELD = 58.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.852, None),  # 1: stop
    (21.054, 0.292, (1.5444, 55.82)),
    (1.989, 0.514, None),
    (3.201, 0.938, (1.5444, 55.82)),
    (-1.067, 0.031, None),  # 5
    (-4.585, 0.21, (1.661, 20.53)),
    (3.743, 0.391, None),
    (2.477, 0.454, (1.5444, 55.82)),
    (2.317, 0.209, None),
    (4.627, 0.421, (1.5444, 55.82)),  # 10
    (-3.645, 0.209, None),
    (0.99, 0.439, (1.661, 20.53)),
    (0.714, 0.547, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.375, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (192.95, 3.3932e-01, -3.681e-01, 3.8565e-01, -2.986e-01, 1.2239e-01, -2.0529e-02, 4.5618e-04),
    3: (-1.6382, 5.8504e-01, -1.9857e-01, -4.0011e-01, 4.3226e+00, -1.0665e+01, 1.2699e+01, -6.258e+00),
    4: (-26.827, 1.1602e-01, 4.8175e-02, -2.1542e+00, 1.1879e+01, -3.7608e+01, 6.0592e+01, -4.1289e+01),
    5: (-5.5896, 4.2945e-01, -5.2371e+00, 2.048e+01, -4.8544e+01, 6.854e+01, -5.3101e+01, 1.721e+01),
    6: (-200.0, 3.8297e-01, -3.7342e+00, 1.2389e+01, -2.5661e+01, 3.2163e+01, -2.2434e+01, 6.7965e+00),
    7: (-185.42, 1.5189e-01, -9.8794e-01, 2.1734e+00, -3.097e+00, 2.7776e+00, -1.4142e+00, 3.2864e-01),
    8: (-9.2218, -2.0932e-01, 4.325e-01, -5.2865e-01, 4.3156e-01, -2.2494e-01, 6.8569e-02, -9.6308e-03),
    9: (-24.092, -4.9673e-02, -4.077e-01, 7.3018e-01, -6.668e-01, 3.7169e-01, -1.1336e-01, 1.4e-02),
    10: (2.2728, 4.1614e-01, -6.7968e-01, 7.3832e-01, -6.507e-01, 3.3065e-01, -8.5357e-02, 8.9298e-03),
    11: (-2.6322, 1.8378e-01, 5.5074e-01, -1.0881e+00, 8.2438e-01, -3.2982e-01, 6.8301e-02, -5.7294e-03),
    12: (-3.7486, -2.7973e-01, 1.8493e-01, -2.8172e-01, 2.793e-01, -1.439e-01, 3.6284e-02, -3.5364e-03),
    13: (-3.033, -1.9358e-01, 7.9758e-02, -1.4727e-02, -2.8847e-03, 1.989e-03, -3.6453e-04, 2.3402e-05),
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
