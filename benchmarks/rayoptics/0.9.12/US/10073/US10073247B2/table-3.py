"""US10073247B2/table-3: wide-angle lens, 5 elements, 1.95 mm, f/1.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.95 / 1.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 1.0, (1.63, 33.8)),  # 1
    (2.806, 3.817, None),
    (4.914, 0.8, (1.634, 20.4)),
    (2.926, 0.53, None),
    (16.916, 1.811, (1.566, 30.2)),  # 5
    (-2.611, -0.405, None),
    (0.0, 0.505, None),  # 7: stop
    (7.578, 3.629, (1.816, 23.8)),
    (-3.973, 0.1, None),
    (-3.438, 0.952, (1.63, 60.1)),  # 10
    (0.0, 1.0, None),
    (0.0, 0.4, (1.508, 64.2)),
    (0.0, 0.858, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.41024, -9.9537e-03, -3.5876e-03, 7.15e-04, -2.6165e-04, 0.0),
    4: (1.159, -3.997e-03, -2.7422e-03, 7.4815e-04, 4.5602e-05, 6.422e-18),
    5: (-82.61, 1.0279e-03, 2.2269e-04, -2.6687e-04, 2.1483e-04, 0.0),
    6: (0.18811, 7.2772e-04, -5.9604e-04, 1.9363e-04, -5.5602e-05, 6.411e-18),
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
