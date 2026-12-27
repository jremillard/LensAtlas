"""US12078786B2/embodiment-3: miniature camera lens, 6 elements, 3.61 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.61 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.184, None),  # 1: stop
    (1.376, 0.623, (1.544, 55.9)),
    (44.071, 0.071, None),
    (8.523, 0.236, (1.64, 23.3)),
    (1.981, 0.176, None),  # 5
    (2.648, 0.628, (1.544, 55.9)),
    (9.952, 0.36, None),
    (-2.231, 0.317, (1.64, 23.3)),
    (-2.513, 0.089, None),
    (2.15, 0.544, (1.544, 55.9)),  # 10
    (1.061, 0.195, None),
    (-21.896, 0.42, (1.544, 55.9)),
    (-4.21, 0.2, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.133, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.10225, -2.155e-02, -4.8157e-02, -1.6315e-02, -6.3356e-02, -6.5097e-02, 9.7823e-03),
    3: (-1.0, -1.1218e-01, -2.7792e-02, -8.9686e-02, -1.2621e-01, 4.8763e-01, -3.5607e-01),
    4: (77.005, -1.4011e-01, 3.2912e-01, -3.9539e-01, 1.7716e-01, 4.4906e-01, -3.9213e-01),
    5: (-9.6828, -1.0672e-02, 3.4305e-01, -1.6648e-01, 1.591e-02, 4.0276e-01, -1.2749e-02),
    6: (-1.0, -1.899e-01, 4.3859e-02, 4.7467e-02, 4.2225e-02, -1.5393e-01, 3.742e-01),
    7: (-10.386, -2.6408e-02, -2.0901e-01, 1.7728e-01, 1.0549e-03, -1.5329e-01, 1.575e-01),
    8: (-22.629, 1.1135e-01, -6.0998e-01, 5.8383e-01, -3.6264e-01, -8.55e-02, 1.7467e-01),
    9: (1.1927, 1.1363e-01, -2.5141e-01, 1.7687e-01, -6.252e-02, -3.4443e-03, 1.3878e-02),
    10: (-20.0, -5.2245e-01, 3.2012e-01, -1.1746e-01, 7.0635e-03, -4.0352e-02, 3.1165e-02),
    11: (-6.4299, -2.1332e-01, 1.2211e-01, -3.441e-02, -2.5702e-02, 1.6141e-02, -2.3361e-03),
    12: (-50.0, 3.4732e-02, -3.6358e-03, -1.4908e-02, 1.9078e-03, 1.2529e-03, -2.3086e-04),
    13: (-90.0, 2.1403e-02, -1.2403e-03, -5.6478e-04, 7.3108e-05, -3.4931e-04, 6.6601e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
