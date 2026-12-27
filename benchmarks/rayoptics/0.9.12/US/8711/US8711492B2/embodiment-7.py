"""US8711492B2/embodiment-7: wide-angle lens, 6 elements, 3.17 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.17 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (66.716, 0.979, (1.713, 53.9)),  # 1
    (2.624, 2.089, None),
    (12.726, 3.8, (1.634, 23.8)),
    (39.635, 0.098, None),
    (0.0, 0.224, None),  # 5: stop
    (18.339, 2.967, (1.535, 56.3)),
    (-3.039, 0.627, None),
    (4.683, 0.745, (1.65, 21.4)),
    (2.424, 0.562, None),
    (7.343, 0.6, (1.847, 23.8)),  # 10
    (5.354, 0.01, None),
    (5.354, 3.8, (1.729, 54.7)),
    (-10.197, 1.0, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.5, None),  # 15
    (0.0, 0.55, (1.517, 64.2)),
    (0.0, 2.156, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (17.0, 4.0441e-04, 3.8426e-04, -8.6446e-05, 1.1512e-05, 9.0564e-22),
    4: (13.0, 2.7541e-03, -3.248e-04, -1.9008e-05, 3.6849e-05, 0.0),
    6: (-2.067, -1.2185e-03, -8.9445e-04, -1.0984e-05, 1.4234e-05, 9.0564e-22),
    7: (-0.42227, 3.7043e-03, -4.3759e-04, 1.2484e-05, -2.17e-06, 0.0),
    8: (-13.605, -3.3786e-03, 1.2189e-04, -4.4526e-06, 6.1548e-07, 7.9386e-21),
    9: (-4.1153, -1.5655e-04, 1.7091e-05, 5.4437e-06, -1.4187e-07, 7.9346e-21),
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
