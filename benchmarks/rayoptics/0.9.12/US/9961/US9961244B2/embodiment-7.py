"""US9961244B2/embodiment-7: miniature camera lens, 7 elements, 5.13 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 5.13 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.105, 1.0, (1.53, 55.8)),  # 1
    (3.756, 2.991, None),
    (-8.092, 3.254, (1.639, 23.5)),
    (-7.264, 1.059, None),
    (5.67, 2.405, (1.544, 55.9)),  # 5
    (-8.174, -0.31, None),
    (0.0, 1.094, None),  # 7: stop
    (14.601, 0.8, (1.639, 23.5)),
    (2.366, 0.141, None),
    (3.516, 2.479, (1.544, 55.9)),  # 10
    (-13.979, 1.729, None),
    (9.349, 0.837, (1.544, 55.9)),
    (9.368, 0.055, None),
    (2.901, 0.886, (1.544, 55.9)),
    (2.466, 1.0, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.651, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (3.489, -5.8202e-04, -1.7751e-06, -1.6208e-07, 4.7185e-08, 0.0, 0.0),
    2: (0.14337, -1.815e-03, -1.0954e-04, -1.0477e-05, -5.0536e-09, 0.0, 0.0),
    3: (4.7516, -1.1464e-03, 1.8406e-05, -8.3274e-06, 2.2411e-06, 0.0, 0.0),
    4: (0.18182, -1.8667e-04, 4.9024e-05, 3.3486e-07, 3.1282e-07, 0.0, 0.0),
    5: (-0.70172, 7.1658e-05, -5.1612e-05, 4.0968e-06, -1.8407e-06, 0.0, 0.0),
    6: (2.492, -1.4624e-03, 7.1064e-05, -1.244e-05, 6.2432e-07, 0.0, 0.0),
    8: (-44.675, -1.948e-02, 3.0001e-03, -3.8059e-04, 2.7214e-05, 0.0, 0.0),
    9: (-3.4984, -4.1534e-03, 1.1575e-03, -1.9334e-05, -6.8603e-06, 0.0, 0.0),
    10: (-2.9888, -8.05e-04, 5.7401e-04, 8.483e-05, -1.5474e-05, 0.0, 0.0),
    11: (-8.5636, -5.6254e-03, 5.3667e-04, 1.3975e-05, -1.1252e-06, 0.0, 0.0),
    12: (6.4837, 3.975e-03, -8.1801e-03, 1.8143e-03, -3.3514e-04, 3.8429e-05, -1.6331e-06),
    13: (9.8209, -1.718e-03, -8.7975e-03, 2.0929e-03, -2.8224e-04, 2.195e-05, -6.681e-07),
    14: (-3.5716, -2.7046e-02, 5.8595e-04, 8.2891e-04, -1.6423e-04, 1.3225e-05, -3.7007e-07),
    15: (-0.90513, -4.4989e-02, 7.2715e-03, -8.3594e-04, 5.351e-05, -1.9589e-06, 4.9281e-08),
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
