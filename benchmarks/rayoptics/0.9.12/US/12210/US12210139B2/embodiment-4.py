"""US12210139B2/embodiment-4: wide-angle lens, 10 elements, 6.31 mm, f/1.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.31 / 1.64

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (250.0, 0.84, (1.806, 40.7)),  # 1
    (7.543, 1.65, None),
    (-57.1822, 3.2, (1.923, 18.9)),
    (-13.368, -0.22, None),
    (0.0, 0.65, None),  # 5: stop
    (-7.0921, 2.03, (1.603, 38)),
    (19.8955, 0.005, (1.514, 38.8)),
    (19.8955, 3.28, (1.618, 63.4)),
    (-9.5238, 0.1, None),
    (18.4636, 3.78, (1.693, 53.2)),  # 10
    (-10.7511, -1.61, None),
    (0.0, 1.71, None),
    (18.4996, 3.59, (1.804, 46.6)),
    (-13.0942, 0.005, (1.514, 38.8)),
    (-13.0942, 0.8, (1.847, 23.8)),  # 15
    (8.1141, 2.35, None),
    (10.1221, 4.96, (1.623, 58.2)),
    (35.2344, 1.0, None),
    (0.0, 0.9, (1.517, 64.2)),
    (0.0, 0.992, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-27.5378, 2.38049e-03, -1.63344e-04, 8.06003e-06, -2.17012e-07, 2.47156e-09),
    2: (-1.33248, 3.85068e-03, -1.09874e-04, 3.29451e-06, 3.95004e-07, -3.96315e-09),
    10: (3.23352, -2.10264e-04, 1.27798e-06, -4.58634e-08, 6.41195e-10, 5.01217e-13),
    11: (0.546766, 1.74738e-04, 8.84185e-07, 5.11059e-08, -1.49236e-09, 2.57862e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 5: 8, 6: 10, 7: 13, 9: 15, 10: 17}  # number: front surface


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
