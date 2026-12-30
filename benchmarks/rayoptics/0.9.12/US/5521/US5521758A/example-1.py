"""Zoom lens with image stabilization, 11 elements, 1 to 9.46 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d14, d17, d24
    1: (0.06, 3.14, 1.21, 0.9249443),
    2: (2.08, 1.12, 0.51, 1.620583),
    3: (2.95, 0.25, 1.24, 0.9093377),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000156712, 0.0, 0.0, 0.0),
    16: (3.25725, -0.0552222, -0.0040601, -0.0153076, -0.00658462),
}  # fmt: skip


def rows(d8, d14, d17, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.2659, 1.58313),  # 1
        (0.0, 0.31, None),
        (5.9024, 0.2347, 1.80518),
        (3.0011, 1.0169, 1.6228),
        (19.0117, 0.0313, None),  # 5
        (3.8646, 0.5632, 1.7725),
        (12.5153, 0.29, None),
        (0.0, d8, None),
        (10.3513, 0.1095, 1.7725),
        (1.1593, 0.37, None),  # 10
        (-2.7567, 0.1095, 1.6968),
        (1.5665, 0.1721, None),
        (1.9293, 0.2659, 1.84666),
        (8.9728, d14, None),
        (0.0, 0.1721, None),  # 15
        (2.3868, 0.438, 1.58313),
        (-7.6694, d17, None),
        (2.4818, 0.0939, 1.84666),
        (1.2043, 0.4693, 1.51633),
        (-10.0064, 0.0235, None),  # 20
        (-55.3935, 0.2659, 1.60311),
        (-3.7088, 0.6258, None),
        (0.0, 0.7822, 1.51633),
        (0.0, d24, None),  # 24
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
