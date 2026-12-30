"""Zoom lens for a video camera, f = 3.755 to 35.248 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.19  # no value depends on it

POSITIONS = {  # d5, d10, d17, d19
    1: (0.5, 9.187, 5.093, 1.0),
    2: (6.828, 2.859, 1.659, 4.434),
    3: (8.894, 0.793, 5.093, 1.0),
}

ASPHERES = {  # surface: K, A4, A6
    8: (0.47044, 0.000434804, -0.000109083),
    12: (-0.920354, -0.000628786, 2.54991e-06),
    13: (-5.77603, -5.9556e-06, -7.77893e-07),
    18: (1.12457, -0.000685352, -6.15819e-05),
}  # fmt: skip


def rows(d5, d10, d17, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (33.176, 0.65, 1.80518),  # 1
        (13.288, 4.3, 1.60311),
        (-57.245, 0.15, None),
        (10.595, 2.25, 1.6968),
        (28.608, d5, None),  # 5
        (28.606, 0.5, 1.7725),
        (3.459, 1.75, None),
        (-5.035, 0.55, 1.66547),
        (3.919, 1.55, 1.80518),
        (196.321, d10, None),  # 10
        (0.0, 0.85, None),
        (5.672, 2.95, 1.60602),
        (-10.236, 0.1, None),
        (12.191, 1.4, 1.60602),
        (-17.726, 0.15, None),  # 15
        (-60.12, 0.5, 1.84666),
        (5.153, d17, None),
        (6.622, 2.0, 1.5145),
        (-49.849, d19, None),
        (0.0, 3.6, 1.51633),  # 20
        (0.0, 1.017112, None),  # 21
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
