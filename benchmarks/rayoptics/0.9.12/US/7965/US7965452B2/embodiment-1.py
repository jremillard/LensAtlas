"""Zoom lens, 15 elements, 1 to 19.082 mm, f/1.65 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d13, d20, d25, d31
    1: (0.1659, 12.3677, 3.3875, 0.4229, 0.003524),
    2: (8.0156, 4.5178, 2.1578, 1.6528, 0.005598),
    3: (12.0596, 0.4739, 2.1485, 1.662, -0.005453),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.00289736, -0.000207478, 9.90963e-06, -7.81114e-07),
    15: (0.0, -9.63562e-05, -3.76299e-06, -8.86104e-06, 1.16385e-06),
    21: (0.0, -0.000777717, -0.00030506, 7.58612e-05, 4.05168e-06),
    22: (0.0, 0.00543664, -0.000931646, 0.000340591, -3.17582e-05),
}  # fmt: skip


def rows(d7, d13, d20, d25, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (185.6556, 0.4028, 1.90366),  # 1
        (13.4778, 2.831, 1.497),
        (-45.0882, 0.0355, None),
        (14.5207, 1.5745, 1.72916),
        (73.3948, 0.0355, None),  # 5
        (16.5815, 1.0146, 1.83481),
        (41.1397, d7, None),
        (13.3663, 0.0474, 1.5361),
        (10.7661, 0.1896, 1.883),
        (2.2512, 1.7006, None),  # 10
        (-3.6114, 0.1422, 1.62004),
        (5.0993, 0.7808, 1.94595),
        (-21.4719, d13, None),
        (0.0, 1.1848, None),
        (4.4935, 0.8294, 1.68893),  # 15
        (-29.5955, 0.4739, 1.834),
        (4.7393, 0.3324, None),
        (5.802, 0.1185, 1.8061),
        (3.6662, 0.7453, 1.48749),
        (-28.9053, d20, None),  # 20
        (3.3229, 1.4828, 1.6935),
        (-6.761, 0.0355, None),
        (-13.9305, 0.1185, 1.834),
        (2.4849, 1.3766, 1.497),
        (-7.4707, d25, None),  # 25
        (0.0, 0.1019, 1.5168),
        (0.0, 0.4645, 1.618),
        (0.0, 0.2915, None),
        (0.0, 0.4028, 1.5168),
        (0.0, 3.673, 1.5168),  # 30
        (0.0, d31, None),  # 31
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
