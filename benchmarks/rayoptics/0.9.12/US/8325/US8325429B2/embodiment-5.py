"""US8325429B2/embodiment-5: miniature camera lens, 5 elements, 3.91 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.91 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.144, None),  # 1: stop
    (1.61336, 0.775, (1.544, 55.9)),
    (-15.7548, 0.05, None),
    (9.7248, 0.251, (1.634, 23.8)),
    (2.36802, 0.463, None),  # 5
    (12.4072, 0.265, (1.634, 23.8)),
    (7.3678, 0.217, None),
    (-4.1291, 0.943, (1.544, 55.9)),
    (-0.86241, 0.269, None),
    (-3.7297, 0.368, (1.544, 55.9)),  # 10
    (1.25413, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.387, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-6.98559, 2.00182e-01, -1.92603e-01, 1.56684e-01, -4.50091e-02, -5.93417e-02, -1.73795e-02),
    3: (-1.0, -6.34975e-02, 1.3528e-02, -1.71711e-01, 2.85303e-01, -3.51336e-01, 1.05986e-01),
    4: (10.0, -6.53333e-02, 2.46611e-02, 1.43004e-01, -6.32506e-01, 8.36609e-01, -4.62123e-01),
    5: (3.12806, -4.10735e-02, 5.65293e-02, 8.45788e-02, -3.25802e-01, 4.02487e-01, -1.81497e-01),
    6: (-1.0, -1.54043e-01, -1.29711e-01, 2.5386e-01, -2.23143e-01, 8.58048e-02, 0.0),
    7: (-1.0, -1.18735e-01, -8.84036e-02, 1.14246e-01, -4.87758e-02, 1.19387e-02, 0.0),
    8: (7.13435, -2.10786e-02, 6.56824e-02, -1.71177e-01, 1.98528e-01, -9.55876e-02, 1.70628e-02),
    9: (-3.51534, -1.17673e-01, 1.13641e-01, -8.84323e-02, 4.35725e-02, -9.71443e-03, 6.63722e-04),
    10: (-29.9889, -9.93844e-03, -2.26513e-02, 8.47034e-03, -5.43249e-04, -1.13709e-04, 1.29413e-05),
    11: (-9.93534, -4.34597e-02, 1.0593e-02, -4.19451e-03, 9.79058e-04, -1.26542e-04, 6.99146e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
