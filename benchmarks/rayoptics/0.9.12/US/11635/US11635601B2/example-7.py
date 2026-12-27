"""US11635601B2/example-7: zoom lens, 17 elements, 46.35 to 97.08 mm, f/4.1 to 4.11. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d3, d13, d28
    1: (46.35, 4.1, 1.3, 16.46, 5.3),
    2: (64.38, 4.1, 6.58, 9.88, 18.87),
    3: (97.08, 4.11, 23.27, 4.25, 29.4),
}

ASPHERES = {  # surface: K, A4, A5, ... A20
    6: (0.0, 5.5056273e-06, -4.8283898e-10, -2.4055394e-09, -1.7287141e-10, -7.1414182e-12, -2.3717632e-13, -7.7201163e-15, -2.9140075e-16, -1.3139224e-17, -6.1964722e-19, -2.5436495e-20, -6.0670435e-22, 2.8293122e-23, 5.3788447e-24, 4.1899822e-25, 8.2102401e-27, -3.9178355e-27),
    7: (0.0, 2.6113957e-06, 5.6799081e-08, -5.9668432e-09, -3.025557e-10, -9.5891941e-12, -2.5513346e-13, -5.5489646e-15, -4.6895759e-17, 4.9623446e-18, 4.3549379e-19, 1.9569224e-20, 1.0922069e-22, -8.1881382e-23, -1.0132742e-23, -7.427475e-25, -2.5191974e-26, 2.0253403e-27),
    15: (0.0, -6.1530809e-06, -3.2568551e-07, 2.6222322e-08, -4.9627119e-11, -2.4423546e-12, 4.2402657e-13, 4.1010609e-14, 2.4167757e-15, 6.1023054e-17, -3.0865946e-18, -7.0392452e-19, -9.8728274e-20, -3.0134086e-21, 1.4282519e-21, 2.7090886e-22, 7.8540216e-24, -1.719762e-24),
    16: (0.0, 7.335542e-06, -2.0318674e-07, 1.9179683e-08, 1.6286662e-11, 5.6745051e-12, 8.1238194e-13, 3.5459947e-14, 5.9529859e-16, -9.4777146e-18, 8.8400193e-18, 1.600752e-18, 1.5591551e-19, 1.1436068e-20, 7.1956929e-22, -1.138603e-22, 1.1624681e-23, -7.2080935e-25),
    20: (0.0, 4.5613561e-07, 3.6645882e-07, -2.7212116e-08, -1.6970586e-10, 6.3203233e-11, 5.3141899e-12, 1.1585211e-13, -1.8967019e-14, -2.947062e-15, -1.7619394e-16, 1.233257e-17, 2.7072118e-18, -1.4155107e-19, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d13, d28):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (63.2996, 1.75, (1.738, 32.33)),  # 1
        (40.433, 11.04, (1.618, 63.33)),
        (700.3446, d3, None),
        (251.5213, 1.4, (1.8061, 40.93)),
        (25.67, 6.9, None),  # 5
        (-477.6426, 3.27, (1.51633, 64.06)),
        (-129.5386, 0.64, None),
        (-79.21, 1.41, (1.48749, 70.24)),
        (31.1271, 5.89, (1.95375, 32.32)),
        (1775.9668, 11.81, None),  # 10
        (-37.3947, 1.01, (1.60311, 60.64)),
        (104.4395, 2.01, (1.85896, 22.73)),
        (373.5024, d13, None),
        (0.0, 2.0, None),  # 14: stop
        (37.1999, 6.81, (1.6935, 53.2)),  # 15
        (-66.0168, 2.32, None),
        (171.2896, 1.0, (1.90366, 31.31)),
        (26.1474, 10.87, (1.43875, 94.66)),
        (-32.749, 2.7, None),
        (-105.4675, 1.0, (1.62426, 23.43)),  # 20
        (-69.917, 1.0, (1.48749, 70.24)),
        (48.1965, 4.31, None),
        (51.1715, 8.01, (1.497, 81.54)),
        (-27.6809, 0.1, None),
        (-111.6873, 1.1, (1.57501, 41.5)),  # 25
        (326.9761, 15.43, None),
        (-21.4497, 1.2, (1.72916, 54.68)),
        (-48.2517, d28, None),
        (-104.921, 4.5, (1.84666, 23.78)),
        (-62.7423, 26.9, None),  # 30
        (0.0, 3.2, (1.5168, 64.2)),
        (0.0, 1.0, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
