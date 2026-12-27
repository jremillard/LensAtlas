"""US12189091B2/embodiment-3: miniature camera lens, 7 elements, 1.3 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.3 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.27, 1.079, (1.773, 49.6)),  # 1
    (3.423, 0.406, None),
    (2.736, 0.485, (1.544, 56)),
    (0.808, 0.765, None),
    (-148.327, 0.93, (1.661, 20.4)),  # 5
    (-4.301, 0.044, None),
    (0.0, -0.004, None),  # 7: stop
    (2.034, 0.591, (1.544, 56)),
    (-1.039, 0.035, None),
    (-51.353, 0.373, (1.661, 20.4)),  # 10
    (1.32, 0.173, None),
    (5.372, 1.105, (1.729, 54.7)),
    (-1.82, 0.157, None),
    (5.964, 0.594, (1.661, 20.4)),
    (1.608, 0.253, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.234, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-3.2249, -1.5218e-02, -1.0955e-03, -7.9765e-04, 4.792e-04, -4.8326e-05, -4.1473e-07),
    4: (-0.69428, 6.1062e-02, 5.2272e-02, -1.1393e-01, 2.7182e-01, -2.6718e-01, 4.0448e-03),
    5: (-99.914, -7.9839e-02, 1.4911e-03, 2.3922e-01, 2.3922e-01, -1.3288e-01, 3.7896e-02),
    6: (30.208, -2.2977e-01, 1.1354e+00, -2.6922e+00, 4.1444e+00, -9.456e-01, 1.2248e+00),
    8: (-24.681, 4.7306e-02, 9.4893e-02, -7.7213e-01, 6.5691e-01, -1.7899e-01, 1.1656e-02),
    9: (-2.8885, -9.6327e-02, -5.8811e-01, 1.0656e+00, -1.1027e+00, -9.395e-02, 4.5787e-03),
    10: (-100.28, -3.1486e-01, 1.648e-01, -2.2585e-01, 3.4615e-01, -2.198e-01, 0.0),
    11: (-9.6943, 1.4157e-02, 3.3176e-02, -2.679e-03, -9.9388e-04, -8.2421e-03, 0.0),
    14: (-132.05, -1.875e-01, -1.6093e-02, 3.6966e-02, -1.2425e-02, 4.5387e-04, 0.0),
    15: (-7.1311, -1.0602e-01, 2.9569e-02, -6.5776e-03, 6.3227e-04, -1.0212e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
