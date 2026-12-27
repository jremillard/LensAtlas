"""US12210139B2/embodiment-8: wide-angle lens, 10 elements, 6.04 mm, f/1.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.04 / 1.72

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (88.6571, 0.7, (1.693, 53.2)),  # 1
    (4.7898, 1.262, None),
    (14.5729, 3.2, (2.001, 25.4)),
    (97.3178, 0.194, None),
    (0.0, 0.399, None),  # 5: stop
    (-7.2385, 1.2, (1.723, 38)),
    (15.0713, 0.005, (1.514, 38.8)),
    (15.0713, 2.556, (1.713, 53.9)),
    (-8.3557, 0.635, None),
    (0.0, -0.535, None),  # 10
    (13.2339, 4.828, (1.693, 53.2)),
    (-8.3706, 0.1, None),
    (43.967, 3.802, (1.729, 54.7)),
    (-6.9378, 0.005, (1.514, 38.8)),
    (-6.9378, 1.611, (1.847, 23.8)),  # 15
    (69.2926, 0.399, None),
    (-144.9275, 4.782, (1.564, 60.8)),
    (0.0, 1.5, None),
    (0.0, 0.9, (1.517, 64.2)),
    (0.0, 0.53, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (31.5559, 1.93084e-03, -1.76036e-04, 9.74962e-06, -2.82761e-07, 3.22836e-09),
    2: (-1.06398, 3.729e-03, 4.68685e-06, -1.80447e-05, 2.68157e-06, -6.93391e-08),
    11: (3.19431, -2.51288e-04, 1.09754e-05, -5.45247e-07, 2.46513e-08, -3.77266e-10),
    12: (-0.315105, 3.55318e-04, 3.40957e-06, 4.57619e-07, -1.97328e-08, 6.21348e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 5: 8, 6: 11, 7: 13, 9: 15, 10: 17}  # number: front surface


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
