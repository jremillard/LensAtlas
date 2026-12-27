"""US10031322B2/example-11: zoom lens, 9 elements, 6.026 to 14.289 mm, f/2.77 to 4.53. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d9, d13, d18
    1: (6.02622, 2.7652, 14.241, 2.1, 2.46549),
    2: (9.31725, 3.4888, 6.97804, 6.51339, 5.31403),
    3: (14.28897, 4.5271, 2.00694, 5.34809, 11.45279),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 2.2504e-05, 2.6875e-06, -1.2962e-07, 2.8718e-09),
    14: (0.0, -9.8664e-05, 4.04e-06, -4.4986e-07, 1.3851e-08),
    20: (0.0, 5.3089e-04, -1.6198e-05, 4.4581e-07, -4.908e-08),
}  # fmt: skip


def rows(d9, d13, d18):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (41.9739, 1.2, (1.7725, 49.6)),  # 1
        (11.1642, 2.9, None),
        (0.0, 6.5, (1.7859, 44.2)),
        (0.0, 6.0, (1.7859, 44.2)),
        (0.0, 0.3971, None),  # 5
        (28.0, 1.2, (1.7433, 49.33)),
        (11.3578, 0.3457, None),
        (9.4845, 1.7925, (1.84666, 23.78)),
        (14.2959, d9, None),
        (0.0, 1.0, None),  # 10: stop
        (47.8757, 1.96, (1.72916, 54.68)),
        (-9.0806, 0.7, (1.72825, 28.46)),
        (-25.4395, d13, None),
        (9.1761, 1.95, (1.7433, 49.33)),
        (75.3616, 0.8461, None),  # 15
        (24.3002, 3.8969, (1.7433, 49.33)),
        (0.0, 1.0, (1.72825, 28.46)),
        (4.8249, d18, None),
        (49.5382, 2.75, (1.6935, 53.2)),
        (-10.0407, 0.8269, None),  # 20
        (0.0, 1.44, (1.54771, 62.84)),
        (0.0, 0.8, None),
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 1.0447, None),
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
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
