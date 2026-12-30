"""Zoom lens, 10 elements, 4.45 to 12.7 mm, f/2.88 to 2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d8, d17, d19, d21
    1: (1.553, 10.984, 1.128, 2.359, 1.242347),
    2: (3.953, 3.778, 7.052, 1.241, 1.284457),
    3: (1.483, 1.0, 12.841, 0.7, 1.349252),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00019527, 5.7342e-09, -2.0853e-07),
    4: (0.0, -0.00017096, -1.0072e-05, -1.0753e-07),
    16: (0.0, -0.0013142, 9.4352e-05, -1.2279e-06),
    17: (0.0, 0.000113, 0.00011926, -6.039e-08),
    18: (0.0, -0.00050806, 2.9779e-06, -3.8526e-08),
}  # fmt: skip


def rows(d4, d8, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (12.938, 1.0, 1.7433),  # 1
        (5.796, 3.5, None),
        (44.528, 1.8, 1.522),
        (-104.899, d4, None),
        (-20.0, 0.8, 1.63854),  # 5
        (10.131, 1.135, None),
        (13.404, 2.0, 1.84666),
        (61.168, d8, None),
        (0.0, 0.6, None),
        (11.382, 2.046, 1.7725),  # 10
        (-52.132, 0.1, None),
        (7.001, 2.783, 1.7545),
        (-24.543, 0.01, 1.514),
        (-24.543, 0.7, 1.84666),
        (6.105, 1.361, None),  # 15
        (-22.829, 1.641, 1.522),
        (-17.058, d17, None),
        (-50.0, 2.8, 1.7433),
        (-10.303, d19, None),
        (0.0, 2.0, 1.5168),  # 20
        (0.0, d21, None),  # 21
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
