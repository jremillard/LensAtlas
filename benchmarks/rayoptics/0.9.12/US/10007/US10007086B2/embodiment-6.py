"""US10007086B2/embodiment-6: wide-angle lens, 8 elements, 2.21 mm, f/2.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.21 / 2.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.714, 0.8, (1.544, 55.9)),  # 1
    (1.953, 1.932, None),
    (10.671, 0.6, (1.806, 40.6)),
    (2.568, 0.275, None),
    (3.186, 2.933, (1.923, 20.9)),  # 5
    (7.374, 0.208, None),
    (0.0, 0.1, None),  # 7: stop
    (5.655, 3.952, (1.729, 54.5)),
    (-3.121, 0.092, None),
    (-2.904, 0.6, (1.959, 17.5)),  # 10
    (-6.327, 0.1, None),
    (21.8, 1.594, (1.806, 40.6)),
    (-15.129, 0.1, None),
    (21.192, 1.497, (1.729, 54.5)),
    (-20.487, 0.1, None),  # 15
    (6.522, 0.918, (1.544, 55.9)),
    (46.605, 1.5, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 1.002, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.23855, 4.3117e-04, -3.4852e-05, -4.7295e-07, 3.1645e-08, -5.8589e-10),
    2: (-0.68821, 2.2987e-03, 2.1671e-04, -2.7854e-06, -1.4195e-05, -1.3224e-16),
    16: (-1.5379, -4.2532e-03, 2.0428e-04, -8.467e-06, -2.0028e-06, -1.0912e-07),
    17: (-98.984, -2.2967e-03, 9.5647e-05, 7.3793e-05, -1.3764e-05, 4.8879e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
