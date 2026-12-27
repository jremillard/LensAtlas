"""US10782506B2/embodiment-8: wide-angle lens, 6 elements, 1.82 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.82 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-5.636, 0.604, (1.534, 55.9)),  # 1
    (9.309, 0.418, None),
    (0.0, 0.076, None),  # 3: stop
    (-7.676, 0.239, (1.669, 19.5)),
    (100.0, 0.04, None),  # 5
    (8.209, 0.655, (1.544, 56)),
    (-1.016, -0.2, None),
    (0.0, 0.24, None),
    (18.371, 0.85, (1.544, 56)),
    (-1.53, 0.279, None),  # 10
    (-0.583, 0.28, (1.669, 19.5)),
    (-1.054, 0.284, None),
    (1.01, 0.328, (1.633, 23.4)),
    (0.866, 0.4, None),
    (0.0, 0.11, (1.517, 64.2)),  # 15
    (0.0, 0.245, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (10.329, 2.1125e-01, -1.4002e-01, 9.2856e-02, -3.8039e-02, 9.2287e-03, -8.7444e-04, 0.0),
    2: (82.507, 4.002e-01, -2.3043e-01, -4.3009e-01, 2.0085e+00, -2.0747e+00, 5.481e-01, 0.0),
    4: (-90.0, -3.817e-01, 6.8889e-01, -3.5835e+00, 3.0627e-01, 0.0, 0.0, 0.0),
    5: (-74.851, -5.2385e-01, 1.2635e+00, -8.0097e-01, -3.1877e+00, 2.4738e+00, 0.0, 0.0),
    6: (79.114, -5.198e-01, 1.3917e+00, 3.2024e-02, -4.6165e+00, 7.142e+00, -3.531e+00, 0.0),
    7: (-0.22128, -1.8295e-01, 1.004e+00, -3.5576e+00, 1.0423e+01, -2.0052e+01, 2.1485e+01, -8.8427e+00),
    9: (41.209, -1.4434e-01, 6.4054e-01, -1.1753e+00, 1.3609e+00, -1.1353e+00, 5.7592e-01, -1.2066e-01),
    10: (-1.6987, 2.4992e-02, -7.1556e-01, 2.3104e+00, -3.2956e+00, 2.297e+00, -7.5528e-01, 9.3461e-02),
    11: (-1.6016, 4.8998e-01, -2.0893e+00, 5.4002e+00, -7.3656e+00, 5.3942e+00, -2.0061e+00, 2.9712e-01),
    12: (-0.86845, 2.2047e-01, -2.9112e-01, 4.5829e-01, -2.809e-01, 7.5812e-02, -8.0668e-03, 1.1505e-04),
    13: (-1.3485, -7.3218e-01, 3.2534e-01, -4.5217e-01, 5.3263e-01, -2.7279e-01, 6.3879e-02, -5.7154e-03),
    14: (-0.96099, -6.4244e-01, 3.4864e-01, -1.0962e-01, 4.946e-03, 7.3268e-03, -1.9383e-03, 1.5148e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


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
