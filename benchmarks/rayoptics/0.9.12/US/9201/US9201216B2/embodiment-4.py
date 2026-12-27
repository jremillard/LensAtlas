"""US9201216B2/embodiment-4: miniature camera lens, 6 elements, 4.55 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.55 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.185, None),  # 1: stop
    (2.368, 0.401, (1.56, 56)),
    (2.1, 0.144, None),
    (1.989, 0.579, (1.535, 55.7)),
    (-163.526, 0.05, None),  # 5
    (5.29, 0.312, (1.639, 23.5)),
    (2.101, 0.172, None),
    (7.684, 0.712, (1.535, 55.7)),
    (-5.915, 0.58, None),
    (-15.858, 0.738, (1.639, 23.5)),  # 10
    (-49.231, 0.139, None),
    (2.148, 0.85, (1.535, 55.7)),
    (1.476, 0.7, None),
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.404, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.9886, -2.3095e-02, -1.9804e-03, -2.6898e-03, -5.2324e-04, -1.4406e-03, 5.7495e-04, 0.0),
    3: (-4.8206, -7.7276e-02, -2.8578e-02, 1.0075e-02, 8.4634e-03, -7.2517e-03, 1.6673e-03, 0.0),
    4: (-4.297, 8.7409e-04, -2.261e-02, -5.2309e-03, 6.8344e-03, 1.051e-03, -1.0142e-03, 0.0),
    5: (-2.671, 6.7928e-02, 1.2522e-02, -2.5227e-02, -7.8041e-03, 8.7892e-03, -1.9027e-03, 0.0),
    6: (-19.984, -3.2817e-02, 3.7923e-02, -2.8382e-02, -6.3503e-03, 1.0622e-02, -2.415e-03, 0.0),
    7: (-4.666, -2.7111e-02, 4.0992e-02, -4.5463e-02, 2.2046e-02, -4.8462e-03, 3.6709e-04, 0.0),
    8: (-0.80101, 1.8137e-02, 4.1092e-03, 5.5748e-03, -5.1634e-03, 1.2072e-03, 4.9311e-04, -1.837e-04),
    9: (2.8574, -4.1161e-03, -2.2113e-02, 2.6087e-02, -1.4231e-02, 6.1527e-03, -7.9443e-04, 0.0),
    10: (-9.7133, 4.2202e-02, -7.3603e-02, 6.4176e-02, -5.8871e-02, 3.3981e-02, -1.0582e-02, 1.3382e-03),
    11: (1.5488, -4.7263e-02, 7.1289e-02, -6.4313e-02, 2.9507e-02, -7.6788e-03, 1.0697e-03, -6.0943e-05),
    12: (-15.306, -9.0507e-02, 1.7675e-02, -2.8586e-03, 2.6984e-05, 4.3984e-05, 4.9484e-06, -9.2829e-07),
    13: (-4.8589, -4.6497e-02, 1.002e-02, -1.5213e-03, 1.2498e-04, -4.6066e-06, 2.0601e-08, 0.0),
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
