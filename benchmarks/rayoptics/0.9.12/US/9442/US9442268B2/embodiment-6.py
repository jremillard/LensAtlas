"""US9442268B2/embodiment-6: miniature camera lens, 4 elements, 1.81 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.81 / 2.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.124, None),  # 1: stop
    (0.769, 0.419, (1.544, 55.9)),
    (3.518, 0.107, None),
    (-79.504, 0.2, (1.64, 23.3)),
    (2.325, 0.155, None),  # 5
    (-2.974, 0.406, (1.544, 55.9)),
    (-0.416, 0.045, None),
    (42.505, 0.206, (1.544, 55.9)),
    (0.45, 0.3, None),
    (0.0, 0.2, (1.517, 64.2)),  # 10
    (0.0, 0.225, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.68076, 1.9352e-01, -2.1566e-01, 3.8076e+00, -1.3505e+01, 0.0, 0.0, 0.0),
    3: (-66.511, -2.3536e-01, -3.1579e+00, 5.5043e+00, -1.7744e+01, 0.0, 0.0, 0.0),
    4: (1.0, -1.166e+00, -4.1824e+00, 4.5404e+00, 7.2926e+01, -1.7017e+02, 0.0, 0.0),
    5: (18.053, -3.6697e-01, -2.6543e+00, 7.3984e+00, 0.0, 0.0, 0.0, 0.0),
    6: (28.829, 6.8299e-01, -3.4056e+00, 5.4196e+01, -4.0908e+02, 1.5752e+03, -3.1587e+03, 2.4643e+03),
    7: (-4.064, -6.7244e-01, 1.0879e+00, 1.7908e+01, -4.2233e+01, -3.0832e+01, 1.6119e+02, -1.2194e+02),
    8: (-90.0, -1.9155e+00, 7.8225e+00, -1.805e+01, 2.7918e+01, -2.7604e+01, 1.5482e+01, -3.7215e+00),
    9: (-7.5531, -1.2374e+00, 3.7692e+00, -8.5627e+00, 1.2803e+01, -1.2114e+01, 6.476e+00, -1.4598e+00),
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
