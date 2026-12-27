"""US9671591B2/embodiment-1: miniature camera lens, 7 elements, 5.04 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.04 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.284, None),  # 1: stop
    (2.233, 0.53, (1.544, 55.9)),
    (16.435, 0.227, None),
    (5.991, 0.25, (1.639, 23.5)),
    (2.411, 0.097, None),  # 5
    (2.758, 0.303, (1.514, 56.8)),
    (3.391, 0.429, None),
    (13.374, 0.69, (1.544, 55.9)),
    (-5.402, 0.209, None),
    (-3.495, 0.32, (1.53, 55.8)),  # 10
    (96.963, 0.095, None),
    (-96.573, 0.494, (1.544, 55.9)),
    (-4.955, 0.355, None),
    (2.407, 1.182, (1.544, 55.9)),
    (1.59, 0.75, None),  # 15
    (0.0, 0.175, (1.517, 64.2)),
    (0.0, 0.354, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.6248, 2.0019e-02, 4.3467e-03, -2.6553e-03, 1.145e-03, 6.2147e-04, -1.3952e-04, -2.4138e-04),
    3: (5.0, -5.5157e-03, 8.5284e-03, -1.2728e-02, 6.5279e-03, 2.1245e-03, -2.8374e-03, 3.2642e-04),
    4: (-7.6836, -2.7241e-02, 7.0085e-03, -1.1189e-02, 9.6814e-03, -3.0487e-03, -3.5311e-04, 5.2475e-05),
    5: (-1.0, -2.524e-02, 1.2755e-02, -5.212e-03, -2.9593e-03, 7.1527e-03, -3.7546e-03, 6.8686e-04),
    6: (0.81379, -5.5024e-02, 2.7296e-02, -2.5116e-02, 1.6585e-02, -9.6047e-03, 5.2744e-03, -1.1018e-03),
    7: (1.7725, -5.3487e-02, 2.0228e-02, -1.3427e-02, 4.8958e-03, -3.9492e-04, 5.597e-04, -1.0316e-04),
    8: (-1.0, -2.6883e-02, -2.9367e-03, -1.7395e-02, 2.9617e-02, -2.6905e-02, 1.1653e-02, -1.7876e-03),
    9: (-2.1444, -9.3886e-03, -2.7477e-02, 1.6418e-02, -8.1849e-03, 2.1391e-03, -1.9905e-04, 3.9771e-05),
    10: (0.29289, 2.7878e-02, -8.1762e-02, 9.594e-02, -6.1399e-02, 2.3015e-02, -4.6577e-03, 3.8835e-04),
    11: (5.0, 1.0192e-01, -1.3693e-01, 6.9012e-02, -1.906e-02, 2.8526e-03, -1.8693e-04, 9.4522e-07),
    12: (-20.0, 1.1933e-01, -1.0169e-01, 3.7754e-02, -8.4802e-03, 9.5315e-04, -1.0509e-05, -4.4244e-06),
    13: (1.5583, -8.8084e-02, 9.5755e-02, -4.7483e-02, 1.3772e-02, -2.3052e-03, 2.0603e-04, -7.6055e-06),
    14: (-10.0, -1.1814e-01, 3.5112e-02, -5.1941e-03, 4.5049e-04, -2.2847e-05, 6.1129e-07, -6.7107e-09),
    15: (-3.4838, -5.7233e-02, 1.7202e-02, -3.3887e-03, 4.2121e-04, -3.2408e-05, 1.4002e-06, -2.5728e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
