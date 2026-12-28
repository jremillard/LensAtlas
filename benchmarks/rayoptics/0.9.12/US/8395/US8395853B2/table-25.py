"""US8395853B2/table-25: miniature camera lens, 5 elements, 3.04 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.04 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.089559, 1.0, (1.514, 56.8)),  # 1
    (0.997481, 3.401, None),
    (0.0, 0.1, None),  # 3: stop
    (6.842058, 0.876, (1.535, 56.3)),
    (-3.370533, 0.114, None),  # 5
    (4.607, 1.207, (1.517, 64.2)),
    (-2.265, 0.2, None),
    (-2.496144, 0.4, (1.583, 30.2)),
    (2.453082, 0.2, None),
    (7.847239, 0.791, (1.514, 56.8)),  # 10
    (-3.251997, 0.5, None),
    (0.0, 0.3, (1.516, 64.1)),
    (0.0, 0.6, None),
    (0.0, 0.4, (1.516, 64.1)),
    (0.0, 1.178, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.1454, 6.87551e-03, -1.66016e-03, -1.18811e-04, 1.27525e-05, 0.0),
    2: (-1.53296, 1.1967e-01, -1.45736e-02, -6.49388e-04, 1.67084e-03, -6.25764e-04),
    4: (-7.13555, -3.15515e-03, -9.18422e-03, 6.09842e-03, -6.56493e-03, 0.0),
    5: (-7.97938, -1.91365e-02, -5.57397e-03, 3.78801e-03, -2.25409e-03, 0.0),
    8: (1.84091, -2.86244e-02, 1.62996e-02, -5.90648e-03, 3.90288e-03, 0.0),
    9: (-1.01356, -1.95903e-02, -3.20674e-03, -1.06387e-03, 3.05352e-04, 0.0),
    10: (-41.061, 4.9346e-02, -1.86004e-03, -1.92828e-03, 5.84932e-05, 0.0),
    11: (-6.76876, 1.39819e-02, 5.43101e-03, 1.0082e-02, -2.87325e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
