"""Compact camera zoom lens with switching groups, 25-107 mm, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d12
    1: (2.7, 10.9, 8.5),
    2: (2.7, 3.67, 36.35),
    3: (0.3, 4.56, 46.97),
    4: (0.3, 2.5, 81.55),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 0.00011393, -2.6409e-07, 3.2823e-09),
    9: (0.0, 7.3887e-05, 6.38e-07, 3.3953e-09),
    10: (0.0, -2.1592e-05, 1.7608e-06, -1.4779e-08),
}  # fmt: skip


def rows(d3, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-15.829, 1.4, 1.883),  # 1
        (22.985, 3.1, 1.78472),
        (-70.081, d3, None),
        (13.854, 3.66, 1.48749),
        (-13.854, 1.1, 1.84666),  # 5
        (-75.178, 0.1, None),
        (33.257, 2.82, 1.72752),
        (-19.476, d8, None),
        (-393.927, 2.66, 1.58547),
        (-20.02, 3.03, None),  # 10
        (-9.428, 1.4, 1.7725),
        (253.774, d12, None),  # 12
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
