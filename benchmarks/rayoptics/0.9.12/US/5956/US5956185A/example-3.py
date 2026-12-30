"""Zoom lens, 11 elements, 36.2 to 77.246 mm, f/2.88 to 5.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d20
    1: (4.3397, 12.0965, 5.998),
    2: (11.6867, 1.0, 44.472),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (47.44974864, 5.733419e-05, 1.39805571e-07, 1.115031642e-09, 7.610090765e-13),
}  # fmt: skip


def rows(d4, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-21.379, 2.0, 1.84666),  # 1
        (-32.461, 0.1, None),
        (-202.664, 2.78, 1.56907),
        (-24.58, d4, None),
        (-28.782, 0.8, 1.61272),  # 5
        (10.106, 4.82, 1.81474),
        (159.131, 0.97, None),
        (-42.734, 3.24, 1.8061),
        (-158.911, 0.15, None),
        (175.836, 3.69, 1.56384),  # 10
        (-25.101, 1.31, None),
        (0.0, 5.12, 1.56907),
        (-11.857, 1.0, 1.84666),
        (-19.101, d14, None),
        (-124.396, 2.31, 1.84666),  # 15
        (-36.704, 0.12, None),
        (-83.295, 1.2, 1.77225),
        (43.278, 8.72, None),
        (-17.456, 1.2, 1.64),
        (-46.384, d20, None),  # 20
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
print(json.dumps(out))
