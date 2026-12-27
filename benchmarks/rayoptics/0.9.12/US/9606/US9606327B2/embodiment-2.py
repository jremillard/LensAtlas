"""US9606327B2/embodiment-2: wide-angle lens, 6 elements, 1.27 mm, f/2.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.27 / 2.38

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.249, 0.24, (1.544, 55.9)),  # 1
    (1.573, 0.676, None),
    (0.0, 0.015, None),  # 3: stop
    (3.41, 0.216, (1.633, 23.4)),
    (2.371, 0.048, None),  # 5
    (-6.501, 0.463, (1.544, 55.9)),
    (-0.883, 0.035, None),
    (1.968, 0.59, (1.544, 55.9)),
    (-0.843, 0.162, None),
    (-0.349, 0.25, (1.633, 23.4)),  # 10
    (-1.091, 0.339, None),
    (0.714, 0.256, (1.544, 55.9)),
    (1.96, 0.35, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.246, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, 8.6327e-01, -1.6889e+00, 2.0138e+00, -9.6607e-01, -5.1757e-01, 8.6486e-01, -3.1387e-01),
    2: (-44.496, 2.1618e+00, -6.1795e+00, 1.2752e+01, -1.9248e+01, 3.0029e+01, -3.9427e+01, 2.1191e+01),
    4: (-31.114, -8.9777e-01, -4.156e+00, 2.464e+01, -1.7759e+02, -1.744e-12, 0.0, 0.0),
    5: (-37.751, -1.5737e-02, -3.652e+00, 6.5791e+00, 1.4561e+00, -6.1967e+01, -3.1787e-13, 0.0),
    6: (-2.5526, 5.3929e-01, -6.3771e-01, 5.0817e+00, -1.3467e+01, 1.3258e+01, 0.0, 0.0),
    7: (-0.77429, -1.2241e+00, 8.6909e+00, -3.8944e+01, 9.7362e+01, -8.1776e+01, 0.0, 0.0),
    8: (-89.679, 1.993e-01, -5.9724e-01, 1.0035e+00, -7.3762e-01, -2.5313e-02, 0.0, 0.0),
    9: (-0.15889, 2.2065e+00, -6.9258e+00, 1.3331e+01, -1.3476e+01, 5.8272e+00, 0.0, 0.0),
    10: (-2.8197, 2.0327e+00, -7.0631e+00, 1.3473e+01, -1.6291e+01, 1.1315e+01, -3.6326e+00, 0.0),
    11: (-0.44558, 1.2142e+00, -1.2482e+00, 4.0414e-01, 4.0739e-01, -4.5463e-01, 1.3108e-01, 0.0),
    12: (-9.3513, 9.414e-01, -6.0599e+00, 1.5863e+01, -2.5124e+01, 2.3415e+01, -1.1731e+01, 2.4196e+00),
    13: (-11.324, 6.3442e-01, -1.9021e+00, 2.7268e+00, -2.5667e+00, 1.5276e+00, -5.1705e-01, 7.4633e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
