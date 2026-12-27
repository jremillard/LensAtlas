"""US9482844B2/embodiment-3: miniature camera lens, 5 elements, 4.08 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.08 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.273, None),  # 1: stop
    (1.602, 0.628, (1.544, 55.9)),
    (6.696, 0.036, None),
    (5.47, 0.24, (1.64, 23.3)),
    (3.153, 0.47, None),  # 5
    (-72.212, 0.35, (1.64, 23.3)),
    (12.134, 0.326, None),
    (-7.268, 0.831, (1.544, 55.9)),
    (-1.2, 0.535, None),
    (-4.376, 0.4, (1.544, 55.9)),  # 10
    (1.815, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.341, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-10.795, 3.0436e-01, -3.7124e-01, 3.5791e-01, -1.7598e-01, 0.0, 0.0, 0.0),
    3: (-49.382, -4.0451e-01, 9.5307e-01, -1.1982e+00, 6.6358e-01, -1.3442e-01, 0.0, 0.0),
    4: (-90.0, -3.8179e-01, 1.0216e+00, -1.0146e+00, 1.1342e-01, 4.3467e-01, -1.8047e-01, 0.0),
    5: (1.2278, -9.6783e-02, 2.9744e-01, -1.059e-01, -1.9943e-01, 1.8942e-01, 0.0, 0.0),
    6: (-90.0, -1.8764e-01, -1.9189e-02, 1.8796e-01, -3.592e-01, 3.5478e-01, -1.4651e-01, 0.0),
    7: (-41.536, -1.4437e-01, 2.7602e-02, -2.7112e-03, 6.9894e-03, 7.1288e-11, 0.0, 0.0),
    8: (8.1089, -9.3816e-03, 3.5832e-03, -1.3016e-02, 1.499e-02, -5.3479e-03, 6.1576e-04, 0.0),
    9: (-2.1782, 2.7044e-02, -3.2901e-02, 2.5862e-02, -6.5797e-03, 5.2052e-04, -5.7324e-06, 0.0),
    10: (-0.65288, 2.408e-03, -1.496e-02, 8.3843e-03, -1.7114e-03, 1.5899e-04, 2.1958e-07, 1.1451e-08),
    11: (-9.6482, -3.6216e-02, 8.7673e-03, -1.9865e-03, 2.7276e-04, -1.7267e-05, 0.0, 0.0),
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
# From surface 11, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[10:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
