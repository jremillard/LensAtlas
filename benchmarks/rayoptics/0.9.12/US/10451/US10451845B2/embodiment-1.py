"""US10451845B2/embodiment-1: miniature camera lens, 7 elements, 4.643 mm, f/1.89. RayOptics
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
EPD = 4.643 / 1.89
HALF_FIELD = 36.74

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.46, None),  # 1: stop
    (1.694, 0.514, (1.544, 56)),
    (2.97, 0.03, None),
    (2.925, 0.412, (1.544, 56)),
    (4.746, 0.023, None),  # 5
    (4.317, 0.257, (2.002, 20.7)),
    (3.085, 0.262, None),
    (7.692, 0.329, (1.756, 45.7)),
    (23.343, 0.42, None),
    (-8.837, 0.369, (1.635, 24)),  # 10
    (-15.572, 0.314, None),
    (8.105, 0.79, (1.544, 56)),
    (-2.856, 0.281, None),
    (-9.485226308, 0.31, (1.535, 56)),
    (1.546786555, 0.5, None),  # 15
    (0.0, 0.21, (1.516, 64.16)),
    (0.0, 0.26, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.40264, 3.895e-03, 2.4517e-03, -7.8896e-03, 5.0691e-03, -1.1978e-03, -1.2572e-03, 4.6072e-04),
    3: (-1.3019, -2.1404e-03, 3.0081e-03, -3.2374e-03, 1.7363e-03, 0.0, 0.0, 0.0),
    4: (2.58, -4.7271e-03, 8.4358e-03, -2.2214e-03, -5.9891e-04, 0.0, 0.0, 0.0),
    5: (12.042, -1.6585e-01, 3.4204e-01, -6.1428e-01, 6.7287e-01, -4.4544e-01, 1.6527e-01, -2.7102e-02),
    6: (11.859, -1.2546e-01, 2.2471e-01, -3.8376e-01, 4.2484e-01, -2.793e-01, 1.0734e-01, -2.0943e-02),
    7: (6.9348, -3.7246e-02, 5.5361e-02, -1.0481e-01, 1.6786e-01, -1.8113e-01, 1.3112e-01, -4.5193e-02),
    8: (22.925, -2.6421e-02, -1.8252e-02, 3.1888e-02, -1.3849e-01, 2.1748e-01, -1.7151e-01, 5.5815e-02),
    9: (64.51, -2.5643e-02, -2.4087e-02, 4.4791e-02, -1.2131e-01, 1.3416e-01, -7.8431e-02, 1.9318e-02),
    10: (-96.302, -9.488e-02, -4.7281e-02, 1.702e-01, -2.591e-01, 2.0982e-01, -9.2544e-02, 1.6745e-02),
    11: (-90.0, -8.4183e-02, -7.4106e-02, 1.5619e-01, -1.4205e-01, 7.5665e-02, -2.1254e-02, 2.3885e-03),
    12: (5.1582, 2.8141e-02, -1.2834e-01, 1.0707e-01, -6.1214e-02, 2.2667e-02, -4.9387e-03, 4.7145e-04),
    13: (-25.957, 9.8832e-02, -9.8528e-02, 4.7774e-02, -1.4632e-02, 2.7526e-03, -2.9259e-04, 1.3493e-05),
    14: (3.4256, -1.3766e-01, 6.0705e-02, -1.2129e-02, 1.3639e-03, -8.684e-05, 2.8091e-06, -3.0495e-08),
    15: (-11.091, -9.7497e-02, 4.0595e-02, -1.118e-02, 1.8467e-03, -1.707e-04, 7.9417e-06, -1.3688e-07),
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
