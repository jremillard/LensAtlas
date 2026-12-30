"""Zoom lens, 8 elements, 39.8981 to 152.4672 mm, f/5 to 12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d14
    1: (1.3, 17.1109, 11.2099),
    2: (5.0934, 11.4627, 25.0647),
    3: (8.2545, 8.7951, 34.5709),
    4: (11.5738, 6.6222, 43.9251),
    5: (14.7622, 4.6728, 54.1517),
    6: (18.6865, 2.8048, 63.13),
    7: (22.796, 0.7641, 74.0611),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (10.0, -0.00011387, 1.709e-07, -8.6011e-09, 8.3707e-10),
    11: (0.0, 3.4195e-05, -2.2486e-07, 7.8689e-09, -1.2675e-10),
    12: (0.0, -6.5248e-06, -3.1778e-07, 9.1662e-09, -1.3875e-10),
}  # fmt: skip


def rows(d3, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (44.216, 3.5, 1.497),  # 1
        (-33.8062, 0.8, 1.7495),
        (-65.343, d3, None),
        (-17.4773, 0.8, 1.8061),
        (6.6145, 3.0, 1.8061),  # 5
        (-751.7838, 1.7, None),
        (0.0, 1.9, None),
        (28.2598, 3.8, 1.5145),
        (-6.6027, 0.8, 1.7495),
        (-10.3878, d10, None),  # 10
        (-137.572, 2.8, 1.68893),
        (-31.0043, 4.5, None),
        (-12.1228, 1.0, 1.755),
        (1000.002, d14, None),  # 14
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
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
out["bf_6"] = focus(lens)
table = rows(*POSITIONS[7])
lens = build(table)
out["f_7"] = focal_length(lens)
out["bf_7"] = focus(lens)
print(json.dumps(out))
