"""Zoom lens, 13 elements, 7.3 to 42 mm, f/3.26 to 4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.37  # no value depends on it

POSITIONS = {  # d5, d10, d15, d21, d27
    1: (0.5, 14.981, 4.773, 0.4, 4.989181),
    2: (8.861, 6.62, 2.488, 2.685, 5.00222),
    3: (14.981, 0.5, 0.2, 4.973, 4.973919),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.9472e-05, 1.9378e-06, -2.3877e-08, 0.0),
    7: (0.0, -6.0653e-06, 2.0752e-06, 1.768e-07, 0.0),
    15: (0.0, 3.2613e-05, 2.1765e-06, -2.2337e-07, 8.9525e-09),
    18: (0.0, -0.00050533, 6.5302e-06, -2.6699e-07, 0.0),
    19: (0.0, 0.0004626, 1.8637e-05, 2.5741e-07, 0.0),
}  # fmt: skip


def rows(d5, d10, d15, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (38.1, 0.8, 1.8335),  # 1
        (25.197, 4.072, 1.48749),
        (-98.604, 0.1, None),
        (19.021, 2.041, 1.63412),
        (36.02, d5, None),  # 5
        (49.673, 0.75, 1.7725),
        (7.233, 4.595, None),
        (-9.793, 0.7, 1.48749),
        (12.8, 1.273, 1.8335),
        (60.435, d10, None),  # 10
        (0.0, 0.5, None),
        (15.868, 1.517, 1.7545),
        (-296.209, 0.01, None),
        (-296.203, 1.0, 1.84666),
        (35.961, d15, None),  # 15
        (6.619, 3.473, 1.5638),
        (-24.792, 1.309, None),
        (-23.223, 1.0, 1.84666),
        (11.411, 1.585, None),
        (12.595, 2.498, 1.58242),  # 20
        (-13.465, d21, None),
        (41.84, 0.8, 1.7545),
        (5.885, 0.245, None),
        (6.199, 2.016, 1.59891),
        (16.34, 1.0, None),  # 25
        (0.0, 3.4, 1.5168),
        (0.0, d27, None),  # 27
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
