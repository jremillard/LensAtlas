"""US10048466B2/embodiment-4: wide-angle lens, 6 elements, 2.45 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.45 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.873, 3.957, (1.729, 54.5)),  # 1
    (2.45, 2.672, None),
    (36.364, 2.373, (1.634, 23.8)),
    (6.987, 0.552, None),
    (8.374, 3.957, (1.847, 23.8)),  # 5
    (8.049, 0.077, None),
    (0.0, 0.1, None),  # 7: stop
    (5.996, 2.728, (1.754, 52.3)),
    (-7.02, 0.1, None),
    (3.833, 1.988, (1.62, 60.3)),  # 10
    (-6.6, 0.118, None),
    (80.535, 0.425, (1.66, 20.4)),
    (3.518, 1.143, None),
    (0.0, 0.85, (1.517, 64.2)),
    (0.0, 1.348, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-3.4227, -3.2557e-04, 2.7542e-06, 0.0),
    2: (-0.85267, 1.1251e-03, 2.6011e-04, 0.0),
    3: (10.0, 1.5052e-03, -1.9044e-04, -9.4086e-06),
    4: (2.4894, 2.8515e-03, -3.594e-04, 1.5459e-05),
    10: (-0.77603, -5.8409e-04, -2.9489e-04, 0.0),
    11: (-0.18274, -2.4204e-03, 6.2427e-04, 0.0),
    12: (-20.0, -8.6194e-03, 1.9032e-03, -4.3541e-05),
    13: (-0.83346, 2.689e-03, 1.9287e-03, -1.2633e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
