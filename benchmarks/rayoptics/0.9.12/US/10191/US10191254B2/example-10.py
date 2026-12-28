"""US10191254B2/example-10: camera lens, 9 elements, 28.2 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 28.2 / 2.06

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    8: (0.0, -4.52e-06, -4.73e-08, 4.64e-10, -3.5e-13),
    9: (0.0, 1.82e-05, -6.29e-08, 5.57e-10, -6.15e-13),
    11: (0.0, -5.29e-05, 3.38e-07, -1.35e-09, 0.0),
    12: (0.0, -5.19e-05, 3.65e-07, -1.3e-09, -3.7e-12),
    13: (0.0, 0.0, 3.09e-07, -8.76e-10, 1.1e-12),
    14: (0.0, 2.68e-05, 2.47e-07, 0.0, 0.0),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (72.567, 1.4, (1.487489, 70.4)),  # 1
    (15.271, 10.231, None),
    (-17.441, 0.8, (1.58144, 40.9)),
    (-1782.041, 0.2, None),
    (36.075, 1.0, (1.846663, 23.8)),  # 5
    (26.243, 6.348, (1.496997, 81.6)),
    (-27.198, 0.2, None),
    (33.775, 5.458, (1.772502, 49.5)),
    (-39.765, 2.3, None),
    (0.0, 2.3, None),  # 10: stop
    (44.681, 1.0, (1.58313, 59.5)),
    (18.127, 8.871, None),
    (-44.784, 3.142, (1.58313, 59.5)),
    (-19.714, 2.428, None),
    (-137.164, 5.845, (1.496997, 81.6)),  # 15
    (-19.682, 5.367, None),
    (-32.556, 1.3, (1.846663, 23.8)),
    (250, 15.309, None),
    (0.0, 2.5, (1.516798, 64.2)),
    (0.0, 1.0, None),  # 20
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
