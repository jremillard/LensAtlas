"""US8576503B2/embodiment-4: miniature camera lens, 4 elements, 3.47 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.47 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.18, None),  # 1: stop
    (1.04908, 0.482, (1.544, 55.9)),
    (30.8356, 0.07, None),
    (-29.0539, 0.26, (1.632, 23.4)),
    (3.0218, 0.529, None),  # 5
    (-2.32845, 0.729, (1.544, 55.9)),
    (-4.7105, 0.137, None),
    (1.38957, 0.493, (1.544, 55.9)),
    (1.15007, 0.45, None),
    (0.0, 0.4, (1.517, 64.2)),  # 10
    (0.0, 0.254, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.612604, 5.21816e-02, 7.59986e-02, -6.94473e-01, 1.96333e+00, -2.37642e+00, -1.98236e+00, 0.0),
    3: (-1.0, -1.25487e-01, -9.63337e-02, -5.77796e-01, 2.03706e+00, -4.59311e+00, 3.01863e-05, 0.0),
    4: (-1.0, -1.77062e-02, 6.82382e-02, -2.00816e-01, 3.57463e-01, 1.11557e+00, -5.32128e+00, 0.0),
    5: (10.1208, 1.54736e-01, 2.38064e-01, 1.36516e-01, 5.94549e-01, 8.80708e-01, 3.01598e-05, 0.0),
    6: (-9.96092, -2.15987e-01, -1.11782e-01, -9.12295e-01, 3.02964e+00, -3.23305e+00, -1.64877e+00, 3.86723e+00),
    7: (8.56904, -5.89115e-01, 8.1565e-01, -8.21883e-01, 3.95292e-01, 1.33161e-01, -1.78524e-01, 3.98864e-02),
    8: (-9.15983, -6.06262e-01, 3.16725e-01, -4.18996e-02, -5.35131e-03, -2.89722e-04, 1.01988e-03, -2.50793e-04),
    9: (-5.51164, -2.59364e-01, 1.37765e-01, -5.58302e-02, 1.12579e-02, 3.18566e-05, -5.85614e-04, 9.42212e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
