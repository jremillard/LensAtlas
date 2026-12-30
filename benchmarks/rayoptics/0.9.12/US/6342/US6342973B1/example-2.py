"""Zoom lens, 10 elements, 1 to 9.56 mm, f/1.84 to 1.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d17, d19
    1: (0.186, 3.182, 1.241, 0.533, 1.012066),
    2: (2.334, 1.034, 0.532, 1.242, 1.019816),
    3: (3.193, 0.175, 1.162, 0.613, 1.054746),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -0.00877, -0.01005, 0.00958, -0.00464),
    14: (0.0, -0.03868, 0.01767, -0.04208, 0.02576),
    17: (0.0, -0.0003, -0.01305, 0.02785, -0.02738),
}  # fmt: skip


def rows(d5, d10, d13, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (14.682, 0.23, 1.846663),  # 1
        (4.976, 1.29, 1.696802),
        (-25.128, 0.04, None),
        (4.163, 0.71, 1.804199),
        (10.667, d5, None),  # 5
        (6.505, 0.13, 1.834999),
        (1.304, 0.67, None),
        (-1.578, 0.13, 1.622994),
        (1.977, 0.4, 1.846663),
        (21.98, d10, None),  # 10
        (2.498, 0.37, 1.583129),
        (-14.385, 0.53, None),
        (0.0, d13, None),
        (3.595, 0.27, 1.693504),
        (-10.002, 0.2, 1.846663),  # 15
        (2.856, 0.69, 1.583129),
        (-2.257, d17, None),
        (0.0, 0.78, 1.516798),
        (0.0, d19, None),  # 19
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
