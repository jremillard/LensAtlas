"""US10422980B2/embodiment-2: miniature camera lens, 7 elements, 3.881 mm, f/2.18. RayOptics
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
EPD = 3.881 / 2.18
HALF_FIELD = 37.395

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.292, 0.21, (1.6509, 21.52)),
    (1.034, 0.115, None),
    (1.599, 0.496, (1.5352, 56.09)),
    (8.074, 0.275, None),  # 5
    (5.162, 0.403, (1.8014, 45.45)),
    (10.856, 0.307, None),
    (-3.721, 0.755, (1.6355, 23.97)),
    (-12.088, 0.225, None),
    (-3.534, 0.578, (1.5352, 56.09)),  # 10
    (-1.063, 0.03, None),
    (4.84, 0.319, (1.5352, 56.09)),
    (2.718, 0.05, None),
    (1.544, 0.27, (2.0018, 19.32)),
    (1.024, 0.763, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.8686, -2.4386e-02, 1.1236e-03, -1.5319e-02, -5.9355e-02, 4.9877e-02, -9.8392e-03, -5.1911e-03),
    3: (-2.2407, 2.4226e-02, -5.1722e-02, -6.854e-03, -1.9396e-02, -4.6918e-02, 4.7946e-03, 2.387e-02),
    4: (-0.95815, -3.2569e-02, 5.1775e-03, 5.5178e-02, -1.1446e-02, -1.892e-03, -1.6386e-03, 1.2193e-02),
    5: (-97.682, -5.992e-02, 3.881e-02, -1.3444e-02, 9.6111e-02, 2.2239e-02, 2.3412e-02, -7.2878e-03),
    6: (-20.195, -6.0919e-02, -2.1129e-02, 5.0959e-02, 7.4958e-03, -3.2651e-03, 1.5849e-04, -8.412e-03),
    7: (-119.73, -7.4884e-02, -2.2376e-02, 1.4481e-02, 1.2915e-02, 3.1478e-03, -1.2025e-02, -2.6842e-04),
    8: (8.6967, -9.3292e-02, -1.2038e-02, 2.1611e-02, 8.7309e-04, -5.7761e-03, 4.3449e-03, 2.4864e-03),
    9: (19.63, -6.4562e-02, 3.3476e-02, -1.2137e-02, 1.5941e-03, 1.9535e-04, -8.0938e-04, 4.6952e-04),
    10: (1.9407, 1.1625e-02, 2.0262e-02, -5.8978e-03, -9.3532e-04, -6.8063e-04, 3.8248e-05, 1.234e-04),
    11: (-3.8171, -5.0256e-02, 3.6957e-02, -4.1524e-03, -4.7244e-04, -5.3004e-05, 2.0856e-05, 3.4756e-06),
    12: (0.0, -2.9881e-02, 1.1532e-03, 3.6506e-04, 2.9495e-05, -9.6469e-06, -4.2928e-07, 1.3367e-07),
    13: (-2.8569, -1.6438e-02, -2.4588e-03, 5.4019e-04, -8.0328e-05, -1.4487e-06, 7.9099e-07, 7.9817e-08),
    14: (-4.0572, -2.9375e-02, 3.4671e-03, -3.2101e-04, 1.5742e-05, 3.3067e-06, -7.7533e-07, 4.1429e-08),
    15: (-4.4165, -2.9666e-02, 3.4722e-03, -2.4336e-05, -1.0105e-05, -3.2098e-06, 4.6872e-07, -2.119e-08),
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
