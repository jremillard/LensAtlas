"""US10656386B2/embodiment-2: wide-angle lens, 6 elements, 2.88 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.88 / 2.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.018, None),  # 1: stop
    (3.748, 0.292, (1.559, 40.4)),
    (0.0, 0.084, None),
    (-5.742, 0.548, (1.544, 56)),
    (-1.436, -0.118, None),  # 5
    (0.0, 0.148, None),
    (2.294, 0.24, (1.66, 20.4)),
    (1.436, 0.493, None),
    (-1.112, 0.281, (1.634, 23.8)),
    (-2.616, 0.03, None),  # 10
    (5.26, 0.763, (1.559, 40.4)),
    (-0.68, 0.03, None),
    (-100.0, 0.44, (1.559, 40.4)),
    (0.739, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),  # 15
    (0.0, 0.474, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (19.906, -2.0017e-01, -2.3112e-01, 7.3478e-02, -4.8673e-01, 6.1186e-01, -3.1013e-01, 0.0),
    3: (0.0, -1.5246e-01, -3.9093e-01, 3.6156e-01, 2.9763e-01, -6.3883e-01, 7.2071e-01, 0.0),
    4: (14.129, 6.3364e-02, -4.9512e-01, 1.0393e+00, -2.0033e+00, 3.8375e+00, -4.0867e+00, 1.6907e+00),
    5: (-0.019719, 6.4676e-02, -2.3206e-01, 3.1032e-02, 9.3167e-01, -2.3542e+00, 2.3405e+00, -8.884e-01),
    7: (-48.119, 1.5915e-01, -1.4659e+00, 3.2325e+00, -4.7837e+00, 4.0793e+00, -1.5888e+00, 1.562e-01),
    8: (-8.9165, 7.8868e-02, -5.075e-01, 9.2034e-01, -1.0448e+00, 7.4129e-01, -2.9072e-01, 4.4192e-02),
    9: (-5.9467, 1.8961e-01, -9.4785e-01, 2.1338e+00, -2.4481e+00, 1.5748e+00, -5.4859e-01, 8.1226e-02),
    10: (-90.0, -3.9291e-02, -3.808e-02, -1.2549e-01, 1.5044e-01, -4.0637e-02, -1.7846e-02, 1.0729e-02),
    11: (-6.2709, -2.1617e-01, 4.8859e-01, -6.1926e-01, 4.7357e-01, -2.178e-01, 5.3649e-02, -5.4416e-03),
    12: (-3.3649, -4.954e-02, -4.5638e-02, 2.8295e-01, -2.4684e-01, 9.3781e-02, -1.6988e-02, 1.2002e-03),
    13: (90.0, 8.1588e-02, -1.8933e-01, 1.2491e-01, -4.4704e-02, 9.4973e-03, -1.1118e-03, 5.4654e-05),
    14: (-5.6993, -4.7351e-02, -3.0041e-03, 7.3871e-03, -2.8235e-03, 5.2577e-04, -5.0156e-05, 1.9479e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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
