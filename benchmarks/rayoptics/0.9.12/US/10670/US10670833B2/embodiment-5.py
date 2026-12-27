"""US10670833B2/embodiment-5: wide-angle lens, 6 elements, 2.83 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.83 / 2.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.683, 2.47, (1.639, 55.5)),  # 1
    (2.801, 2.35, None),
    (22.918, 4.0, (1.834, 37.2)),
    (-5.644, 0.131, None),
    (0.0, 0.738, None),  # 5: stop
    (6.475, 0.47, (1.639, 23.5)),
    (2.343, 0.3, None),
    (5.134, 1.326, (1.534, 55.9)),
    (9.881, 0.039, None),
    (0.0, 0.256, None),  # 10
    (2.124, 2.544, (1.534, 55.9)),
    (-2.331, 0.552, None),
    (-1.054, 0.77, (1.639, 23.5)),
    (-1.925, 0.6, None),
    (0.0, 0.4, (1.517, 64.2)),  # 15
    (0.0, 1.059, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-16.443, -6.0569e-02, 1.6003e-02, 2.8702e-04, -3.1902e-03, 6.4821e-04),
    7: (-0.37356, -8.6654e-02, 2.5668e-02, -3.5565e-03, -5.7862e-04, 1.1955e-04),
    8: (-38.602, 2.0839e-02, -1.8697e-02, 8.6579e-03, -1.7691e-03, 1.3064e-04),
    9: (2.2359, -8.8732e-02, 3.0297e-02, -9.656e-03, 1.7338e-03, -1.1291e-04),
    11: (-4.9629, -2.1791e-02, 7.9416e-03, -2.974e-03, 4.8207e-04, -2.595e-05),
    12: (-0.39151, 2.5579e-02, -8.0374e-03, 2.0204e-03, -2.4443e-04, 1.3797e-05),
    13: (-1.5615, 2.7353e-02, -6.501e-03, 1.4782e-03, -2.054e-04, 1.1479e-05),
    14: (-1.0903, 3.8142e-02, -2.3673e-03, -6.901e-05, 4.896e-06, 5.4946e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 6: 13}  # number: front surface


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
