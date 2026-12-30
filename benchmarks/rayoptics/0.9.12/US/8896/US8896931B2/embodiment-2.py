"""Zoom lens, 7 elements, 6.7 to 32.16 mm, f/3.6 to 4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.34  # no value depends on it

POSITIONS = {  # d4, d8, d11, d15
    1: (0.855, 17.02, 5.164, 8.64),
    2: (9.998, 7.87, 2.963, 10.84),
    3: (17.504, 0.37, 1.509, 12.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.23e-06, 1.429e-07, -1.169e-09, 0.0),
    2: (0.0, 3.414e-05, -4.21e-07, 1.949e-09, 0.0),
    3: (0.0, 4.608e-05, -8.4e-07, 2.213e-09, 0.0),
    4: (0.0, 5.968e-05, -4.702e-07, 5.611e-10, 0.0),
    5: (0.0, 0.0004208, -1.374e-06, 0.0, 0.0),
    6: (0.0, -0.0008908, 6.322e-05, -3.601e-06, 4.788e-08),
    7: (0.0, -0.0003301, 5.052e-05, -2.322e-06, 0.0),
    8: (0.0, -0.0002327, 2.622e-05, -2.085e-06, 0.0),
    9: (0.0, -0.0002108, -2.647e-06, 9.534e-07, -1.048e-07),
    10: (0.0, -0.0001432, 6.335e-06, 0.0, 0.0),
    12: (0.0, -0.001046, -3.709e-05, -2.441e-06, 1.3e-07),
    13: (0.0, -0.001207, 4.481e-06, 0.0, 0.0),
    14: (0.0, -0.0009361, 1.545e-05, 2.319e-06, 0.0),
}  # fmt: skip


def rows(d4, d8, d11, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-147.831, 0.8, 1.635),  # 1
        (44.377, 1.096, None),
        (20.687, 4.79, 1.531),
        (-26.739, d4, None),
        (-13.038, 0.7, 1.531),  # 5
        (5.124, 1.761, None),
        (9.649, 1.88, 1.635),
        (22.869, d8, None),
        (9.847, 0.855, 1.583),
        (16.166, 1.0, None),  # 10
        (0.0, d11, None),
        (7.939, 3.3, 1.497),
        (-9.83, 0.882, None),
        (9.794, 0.55, 1.635),
        (5.072, d15, None),  # 15
        (0.0, 0.38, 1.552),
        (0.0, 1.84, None),
        (0.0, 0.5, 1.517),
        (0.0, 0.99, None),  # 19
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
