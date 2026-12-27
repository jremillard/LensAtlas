"""US10073247B2/table-18: wide-angle lens, 5 elements, 1.65 mm, f/1.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.65 / 1.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (49.017, 1.0, (1.816, 23.8)),  # 1
    (3.1, 4.184, None),
    (-27.442, 0.814, (1.616, 23.5)),
    (13.576, 1.471, None),
    (48.021, 2.08, (1.654, 32.2)),  # 5
    (-3.706, -0.502, None),
    (0.0, 0.602, None),  # 7: stop
    (3.763, 2.347, (1.508, 64.2)),
    (-4.727, 0.098, None),
    (-3.892, 0.8, (1.616, 23.5)),  # 10
    (-15.908, 1.25, None),
    (0.0, 0.4, (1.508, 64.2)),
    (0.0, 1.453, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-1.0, -7.0724e-03, -7.0495e-04, 2.182e-04, -4.7408e-05, 3.0143e-19, 4.6353e-21, 6.9391e-23),
    4: (8.7013, 2.7246e-03, 2.6736e-04, 2.5971e-04, 1.1719e-06, 3.0237e-19, 4.632e-21, 6.9361e-23),
    10: (0.44901, 1.588e-03, -3.1079e-04, 3.3283e-04, -3.4083e-05, 7.9167e-10, 4.6342e-21, 6.9362e-23),
    11: (-1.0, 2.3059e-03, 1.5767e-04, 1.539e-04, -6.628e-06, 6.3261e-09, 4.6313e-21, 6.9361e-23),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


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
