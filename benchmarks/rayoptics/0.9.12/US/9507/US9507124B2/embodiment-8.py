"""US9507124B2/embodiment-8: wide-angle lens, 4 elements, 1.39 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.39 / 2.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.762, 0.3, (1.634, 23.8)),  # 1
    (0.717, 0.845, None),
    (0.0, 0.081, None),  # 3: stop
    (4.709, 0.733, (1.544, 55.9)),
    (-0.932, 0.07, None),  # 5
    (7.412, 0.656, (1.544, 55.9)),
    (-0.5, 0.04, None),
    (-0.563, 0.25, (1.634, 23.8)),
    (100.0, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.696, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.28491, 8.9482e-01, -1.7298e+00, 3.4292e+00, -3.8627e+00, 1.488e+00, 0.0, 0.0),
    2: (-2.6796, 2.7286e+00, -2.0392e+00, 4.4126e+00, 2.9041e+01, -6.6571e+01, 0.0, 0.0),
    4: (-73.234, 9.0878e-02, -1.8727e+00, 2.4158e+01, -1.8691e+02, 6.2334e+02, -7.0874e+02, 0.0),
    5: (-0.34659, 3.8477e-01, -1.2862e+00, 1.9962e+00, -3.4605e+00, 3.9044e+00, -1.7012e+00, 0.0),
    6: (-3.3332, 2.1416e-01, -3.5268e-01, -1.1955e+00, 2.1516e+00, -9.1187e-01, 2.5721e-01, 0.0),
    7: (-3.0131, 3.1968e-01, -2.3389e+00, 5.2797e+00, -5.6892e+00, 2.9616e+00, -1.1138e-01, 0.0),
    8: (-2.8568, 1.5916e+00, -9.4809e+00, 2.3718e+01, -2.7486e+01, 1.1376e+01, 4.5134e+00, -4.0926e+00),
    9: (-2.5236, 9.4693e-01, -4.2405e+00, 1.0021e+01, -1.3775e+01, 1.1082e+01, -4.8026e+00, 8.5274e-01),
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
