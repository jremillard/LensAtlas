"""US9857559B2/embodiment-3: miniature camera lens, 6 elements, 6.07 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.07 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.481, None),  # 1: stop
    (1.861, 0.704, (1.544, 55.9)),
    (9.374, 0.062, None),
    (9.904, 0.23, (1.64, 23.3)),
    (2.773, 0.405, None),  # 5
    (2.924, 0.606, (1.544, 55.9)),
    (3.893, 0.69, None),
    (662.205, 0.256, (1.64, 23.3)),
    (-39.348, 0.11, None),
    (1.535, 0.342, (1.544, 55.9)),  # 10
    (1.381, 1.376, None),
    (-10.997, 0.449, (1.544, 55.9)),
    (15.281, 0.3, None),
    (0.0, 0.285, (1.517, 64.2)),
    (0.0, 0.356, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.22333, -4.4841e-04, -7.8204e-03, 1.9163e-02, -2.5934e-02, 1.6056e-02, -4.425e-03),
    3: (-1.0, -4.008e-02, 7.0544e-02, -2.0424e-02, -4.6911e-02, 4.1157e-02, -1.0395e-02),
    4: (49.704, -1.1481e-01, 1.815e-01, -1.1074e-01, -2.2582e-03, 3.3399e-02, -1.0292e-02),
    5: (-11.69, -3.2068e-02, 1.1619e-01, -7.0774e-02, 2.0078e-02, 7.01e-03, -9.6895e-04),
    6: (-0.029767, -7.6879e-02, 1.2464e-02, -4.2649e-03, 1.1291e-02, -1.2367e-02, 5.0173e-03),
    7: (-5.3252, -4.3387e-02, -2.2171e-02, 1.5203e-02, -4.9124e-04, -5.6099e-03, 2.4788e-03),
    8: (-50.0, 1.4352e-01, -2.0305e-01, 1.6955e-01, -1e-01, 3.4502e-02, -4.5652e-03),
    9: (-14.079, 7.6047e-02, -9.8651e-02, 5.8988e-02, -2.2166e-02, 4.3706e-03, 3.3138e-04),
    10: (-4.3881, -1.4369e-01, 1.3565e-02, -1.3275e-02, 8.0197e-03, -1.8793e-03, -2.6672e-04),
    11: (-3.3508, -9.8487e-02, 7.7099e-03, 1.1459e-02, -5.3996e-03, 9.5782e-04, -4.3261e-05),
    12: (-1.0, -6.7196e-02, 1.3477e-02, -1.4277e-03, 1.7355e-05, 3.9541e-05, -3.7683e-06),
    13: (-50.0, -7.1444e-02, 1.0519e-02, -1.4535e-03, 1.1041e-04, 6.5097e-08, -1.4125e-06),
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
