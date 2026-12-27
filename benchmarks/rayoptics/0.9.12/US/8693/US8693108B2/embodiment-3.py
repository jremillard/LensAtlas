"""US8693108B2/embodiment-3: miniature camera lens, 5 elements, 2.92 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.92 / 2.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.144, None),  # 1: stop
    (1.394, 0.53, (1.535, 56.3)),
    (23.109, 0.266, None),
    (-1.295, 0.23, (1.65, 21.4)),
    (-2.686, 0.067, None),  # 5
    (2.21, 0.302, (1.544, 55.9)),
    (41.667, 0.36, None),
    (-1.148, 0.489, (1.544, 55.9)),
    (-0.626, 0.06, None),
    (3.423, 0.374, (1.535, 56.3)),  # 10
    (0.674, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.336, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.4717, 1.7999e-02, 2.301e-01, -1.389e+00, 3.2587e+00, -4.0968e+00, 1.3267e+00),
    3: (10.0, -1.1302e-01, -3.2532e-01, 4.0844e-01, -1.5411e+00, 2.1875e+00, -1.1185e+00),
    4: (-2.754, 7.4733e-02, -2.1034e-01, -2.0637e-01, 5.2996e-01, 7.3954e-01, -7.7139e-01),
    5: (-16.678, -7.0864e-02, 5.3593e-01, -7.6414e-01, -1.5536e-01, 1.7505e+00, -1.2232e+00),
    6: (-17.951, -1.9723e-01, 4.7155e-01, -1.8328e+00, 4.3989e+00, -7.1383e+00, 4.1677e+00),
    7: (-20.0, -1.2097e-01, -3.8122e-01, 1.2589e+00, -1.8699e+00, 9.1349e-01, 6.6429e-02),
    8: (-0.75577, -1.5187e-02, -3.7454e-01, 5.1757e-01, 9.5291e-01, -1.4895e+00, 5.1843e-01),
    9: (-3.5827, -3.9053e-01, 5.5357e-01, -9.5666e-01, 1.3978e+00, -9.0242e-01, 2.0177e-01),
    10: (-89.664, -1.5196e-01, -5.9941e-03, 8.1272e-02, -8.9404e-02, 3.5154e-02, -4.2032e-03),
    11: (-6.3329, -1.7302e-01, 1.2834e-01, -8.38e-02, 3.2323e-02, -7.0599e-03, 6.5483e-04),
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
