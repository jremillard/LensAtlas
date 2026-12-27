"""US9904014B1/embodiment-5: miniature camera lens, 7 elements, 2.548 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.548 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (422.3797336, 5.325, (2.001, 29.13)),  # 1
    (20.13645672, 16.735, None),
    (-46.67535661, 9.362, (1.497, 81.56)),
    (8.689511396, 12.42, None),
    (116.1534168, 9.496, (2.002, 19.32)),  # 5
    (-29.43764072, 7.46, None),
    (0.0, 0.225, None),  # 7: stop
    (9.828482715, 2.521, (1.544, 55.96)),
    (-9.905556538, 0.2, None),
    (-21.8759728, 0.654, (1.661, 20.4)),  # 10
    (5.442205584, 0.224, None),
    (5.60942038, 4.264, (1.544, 55.96)),
    (-8.340838485, 0.382, None),
    (-8.229570064, 0.546, (1.661, 20.4)),
    (-19.45624788, 6.478, None),  # 15
    (0.0, 1.55, (1.517, 64.2)),
    (0.0, 0.461, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (46.54639, 6.232796e-06, -1.339705e-09, 4.409286e-14, -2.394721e-18),
    2: (0.0, -2.30279e-05, 2.589581e-08, 1.589886e-11, 3.293961e-14),
    3: (0.0, 2.494173e-05, -2.240256e-08, 7.427334e-12, 9.021052e-15),
    4: (0.0, 9.560846e-05, -6.662419e-07, -6.536767e-09, 1.838658e-10),
    5: (78.63171, -1.209355e-04, -3.207299e-07, 1.077777e-08, -6.81615e-11),
    6: (-4.823853, -1.299938e-04, 9.851989e-07, -6.266384e-09, 6.526565e-12),
    8: (-15.60618, 1.253604e-03, -7.863244e-05, 3.372428e-06, -1.010607e-07),
    9: (0.3163401, 2.647003e-03, -1.936e-04, 6.959131e-06, -1.143419e-07),
    10: (0.0, 1.302192e-03, -1.674594e-04, 6.869099e-06, -7.655374e-08),
    11: (-0.2150698, -3.782007e-03, 6.098017e-05, -6.29211e-08, -2.420471e-08),
    12: (-0.07709144, -2.751315e-03, 4.948233e-05, 4.567442e-07, -9.587696e-08),
    13: (0.3672865, -5.207225e-04, 2.677209e-05, -8.972603e-08, -1.241054e-08),
    14: (0.198263, -5.584642e-05, -6.710895e-05, 6.813027e-06, -9.729343e-08),
    15: (5.502533, 8.575613e-04, -6.401309e-05, 5.712426e-06, -8.137282e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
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


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
