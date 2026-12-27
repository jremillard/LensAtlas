"""US10185128B2/embodiment-9: miniature camera lens, 5 elements, 3.44 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.44 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.55, 0.517, (1.545, 56)),  # 1
    (-56.866, -0.03, None),
    (0.0, 0.065, None),  # 3: stop
    (83.423, 0.21, (1.634, 23.8)),
    (4.734, 0.453, None),  # 5
    (86.41, 0.21, (1.671, 19.3)),
    (6.715, 0.197, None),
    (-5.426, 1.035, (1.544, 55.9)),
    (-0.791, 0.046, None),
    (54.423, 0.541, (1.515, 56.5)),  # 10
    (0.793, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.644, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-5.1773, 1.3976e-01, -5.3487e-02, -3.0611e-01, 6.814e-01, -9.547e-01, 5.0238e-01, 0.0),
    2: (9.6813, -2.5804e-01, 7.6348e-01, -1.8265e+00, 2.935e+00, -3.0259e+00, 1.5328e+00, 0.0),
    4: (90.0, -2.1058e-01, 1.0295e+00, -2.0638e+00, 2.772e+00, -1.7692e+00, 4.5884e-01, 0.0),
    5: (-8.8319, -4.1475e-02, 3.8982e-01, -8.7188e-01, 1.2095e+00, -9.5614e-01, 2.942e-01, 0.0),
    6: (0.0, -3.823e-01, -5.8296e-01, 3.1442e+00, -8.9637e+00, 1.1836e+01, -6.2151e+00, 0.0),
    7: (-22.054, -2.6597e-01, -5.0979e-01, 2.1256e+00, -4.3139e+00, 5.0471e+00, -3.0789e+00, 7.8181e-01),
    8: (-31.417, 5.383e-02, -4.4465e-01, 6.8017e-01, -3.8557e-01, 3.9873e-02, 4.0479e-02, -1.1585e-02),
    9: (-4.2951, -2.1492e-01, 1.7704e-01, -2.249e-01, 2.2529e-01, -1.1196e-01, 2.7448e-02, -2.7742e-03),
    10: (-1.0, -1.3369e-01, -1.6016e-01, 2.7875e-01, -1.7897e-01, 5.9285e-02, -9.9092e-03, 6.5574e-04),
    11: (-5.4135, -1.1829e-01, 5.7944e-02, -2.0858e-02, 4.9222e-03, -7.5627e-04, 6.7215e-05, -2.5874e-06),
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
