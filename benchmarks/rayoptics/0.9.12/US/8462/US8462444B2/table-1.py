"""Zoom lens, 9 elements, 20.52 to 48.52 mm, f/3.58 to 5.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.93  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d14, d18
    1: (1e10, 18.52235, 2.96086, 4.96302, 21.12195),
    2: (1e10, 8.07158, 4.31211, 3.61178, 29.78063),
    3: (1e10, 1.50189, 6.27206, 1.65182, 42.4551),
    4: (190.0, 21.55631, 2.96086, 4.96302, 21.12195),
    5: (190.0, 11.10554, 4.31211, 3.61178, 29.78063),
    6: (190.0, 4.53584, 6.27206, 1.65182, 42.4551),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 9.51937e-05, 2.44053e-07, 1.92516e-09),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (43.5, 1.2, 1.7433),  # 1
        (13.189, 5.92, None),
        (-52.932, 1.2, 1.65844),
        (100.0, 0.22, None),
        (28.26, 2.36, 1.92286),  # 5
        (64.817, d6, None),
        (23.094, 2.55, 1.48749),
        (-31.89, 0.51, None),
        (0.0, 0.51, None),
        (15.386, 3.72, 1.63854),  # 10
        (-183.0, 1.2, 1.84666),
        (23.717, d12, None),
        (-26.0, 0.94, 1.497),
        (106.9, d14, None),
        (34.0, 3.5, 1.51424),  # 15
        (-24.9, 1.17, None),
        (-27.827, 1.1, 1.5168),
        (-183.0, d18, None),
        (0.0, 2.0, 1.5168),
        (0.0, 1.0, None),  # 20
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_6"] = focus(lens)
print(json.dumps(out))
