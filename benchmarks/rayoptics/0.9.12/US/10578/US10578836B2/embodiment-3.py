"""US10578836B2/embodiment-3: miniature camera lens, 7 elements, 3.805 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.805 / 2.2
HALF_FIELD = 38.39

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.15, None),  # 1: stop
    (33.3483, 0.21, (1.6713, 19.24)),
    (11.1244, 0.027, None),
    (2.6835, 0.56, (1.5445, 55.99)),
    (-5.7817, 0.03, None),  # 5
    (2.9004, 0.244, (1.6713, 19.24)),
    (2.4514, 0.514, None),
    (8.9907, 0.292, (1.6713, 19.24)),
    (5.2087, 0.14, None),
    (-4.7215, 1.41, (1.5352, 56.09)),  # 10
    (-0.747, 0.03, None),
    (-3.0793, 0.283, (1.5352, 56.09)),
    (-11.5086, 0.03, None),
    (5.4464, 0.5, (1.883, 40.81)),
    (1.0689, 0.547, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (42.411, -1.3816e-01, 5.3151e-02, -2.2368e-02, 1.1386e-02, 6.1229e-02, -1.0285e-01, 4.8712e-02),
    3: (-71.652, -2.1156e-01, 1.9728e-01, -2.4663e-01, 3.995e-01, -4.237e-01, 2.4115e-01, -5.449e-02),
    4: (-8.4296, -2.3617e-03, 2.8581e-02, -3.589e-02, 3.6074e-03, -9.6841e-03, 2.3571e-02, -1.5627e-02),
    5: (-85.89, -1.3997e-02, -2.2212e-01, 3.7084e-01, -3.743e-01, 2.3326e-01, -8.2456e-02, 8.9766e-03),
    6: (0.0, -8.0914e-02, -1.9332e-01, 4.0965e-01, -4.4557e-01, 3.5705e-01, -1.8496e-01, 4.119e-02),
    7: (0.0, -1.2243e-01, -7.1122e-03, 3.6498e-02, -5.5919e-02, 8.3286e-02, -6.9366e-02, 1.9581e-02),
    8: (15.819, -1.6288e-01, -8.8923e-03, -2.5591e-02, 1.1602e-02, 2.2721e-02, -1.4925e-02, 2.7911e-03),
    9: (7.5383, -1.1788e-01, 1.1221e-02, 3.8186e-03, 2.8464e-03, 3.2434e-03, -9.1107e-04, -2.283e-04),
    10: (4.3162, 1.6855e-02, 2.2227e-02, -8.1937e-03, -1.1241e-04, 1.3318e-03, 3.1606e-04, -2.7528e-04),
    11: (-3.4227, -6.8184e-02, 2.3198e-02, -2.0283e-03, -3.5227e-04, -1.8434e-05, 4.0504e-05, 2.064e-05),
    12: (-41.241, -4.4564e-02, -2.3789e-03, 1.3443e-04, -3.0054e-04, 1.7939e-06, -1.7494e-06, 8.4027e-06),
    13: (25.727, 2.3958e-02, -8.5484e-03, -1.5576e-04, 1.3219e-04, 2.1606e-05, -8.0512e-07, -6.0999e-07),
    14: (-41.017, 1.3155e-03, -1.1562e-03, -9.108e-05, 8.087e-06, 2.7394e-06, 2.8372e-07, -6.6853e-08),
    15: (-8.4323, -1.8128e-02, 2.9487e-03, -2.7804e-04, -7.6454e-07, 6.4159e-07, 1.3139e-07, -8.8333e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
