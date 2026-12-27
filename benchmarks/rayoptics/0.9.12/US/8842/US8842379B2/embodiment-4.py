"""US8842379B2/embodiment-4: wide-angle lens, 4 elements, 1.61 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.61 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.481, 0.483, (1.64, 23.3)),  # 1
    (1.186, 0.263, None),
    (0.0, 0.038, None),  # 3: stop
    (-74.239, 0.728, (1.544, 55.9)),
    (-0.612, 0.197, None),  # 5
    (-0.256, 0.23, (1.64, 23.3)),
    (-0.618, 0.079, None),
    (0.606, 0.608, (1.544, 55.9)),
    (12.014, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),  # 10
    (0.0, 0.474, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-12.53, 5.7705e-01, -6.6306e-01, 9.1776e-01, -5.0045e-01, 4.9308e-02),
    2: (2.489, 2.1719e-01, -7.038e-01, 4.799e-01, -7.9245e+00, -7.5495e-11),
    4: (-20.0, -4.8705e-01, 2.5225e+00, -5.1094e+01, 1.9606e+02, -9.1537e-11),
    5: (-0.88843, -1.4936e-01, -8.212e-01, -2.2187e+00, 5.5755e+00, 3.4287e-10),
    6: (-2.0427, -1.4035e+00, 1.8061e+00, -9.549e-01, 1.2733e+01, -1.7705e+01),
    7: (-0.72439, 3.558e-01, -7.8243e-01, 2.0633e+00, -1.2747e+00, 1.1994e-02),
    8: (-6.496, 1.7532e-02, 3.8496e-02, -6.224e-02, 1.6698e-02, -8.2144e-04),
    9: (3.0, 4.5691e-02, 5.6942e-02, -9.1327e-02, 3.083e-02, -2.8765e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
