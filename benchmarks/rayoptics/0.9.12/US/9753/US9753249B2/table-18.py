"""US9753249B2/table-18: miniature camera lens, 6 elements, 5.68 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.68 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-10.521, 0.75, (1.544, 56)),  # 1
    (8.632, 0.943, None),
    (166.405, 1.158, (1.544, 56)),
    (-11.997, 5.298, None),
    (0.0, -0.154, None),  # 5: stop
    (7.654, 1.196, (1.544, 56)),
    (11.61, 0.281, None),
    (-9.999, 1.252, (1.544, 56)),
    (-7.153, 0.1, None),
    (4.176, 2.307, (1.544, 56)),  # 10
    (-6.732, 0.112, None),
    (46.79, 1.519, (1.66, 20.4)),
    (3.578, 1.0, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.3, None),  # 15
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 3.242, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-14.76, 9.8043e-04, 1.399e-06, 0.0),
    2: (2.584, -2.1692e-04, -5.1302e-05, 0.0),
    3: (-16.0, -2.1145e-04, 1.9655e-05, 0.0),
    4: (-6.6098, 2.1628e-03, 5.1845e-05, 4.7575e-06),
    6: (-13.243, -3.2873e-04, -3.2844e-04, -2.1862e-05),
    7: (-64.729, -4.8061e-03, 6.346e-05, -6.646e-06),
    8: (-14.914, 2.576e-03, 2.4844e-04, 0.0),
    9: (-4.1609, 9.9053e-04, 1.2523e-04, 0.0),
    10: (-3.6384, -9.1707e-04, -2.2201e-04, 0.0),
    11: (-0.60449, -7.6337e-04, -5.7438e-05, 0.0),
    12: (-58.0, -1.8617e-03, 2.2887e-05, 0.0),
    13: (0.14469, -1.8759e-03, -2.1376e-04, -2.1452e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
