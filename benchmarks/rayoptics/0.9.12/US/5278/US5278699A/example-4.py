"""Zoom lens, 9 elements, 39.1 to 102 mm, f/4.2 to 8.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (3.11, 12.9, 11.283998),
    2: (7.55, 7.59, 25.437506),
    3: (11.56, 2.81, 53.187098),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 6.30085e-05, -5.16754e-08, 1.05593e-09),
    13: (-1.0, 8.0292056e-05, -1.0800984e-08, 4.0301527e-09),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-32.662, 1.3, 1.84666),  # 1
        (-50.643, 0.2, None),
        (23.873, 3.23, 1.51112),
        (-66.642, d4, None),
        (-17.642, 1.4, 1.83481),  # 5
        (17.642, 2.18, 1.72825),
        (-290.344, 0.2, None),
        (35.405, 1.5, 1.60342),
        (9.464, 3.51, 1.62299),
        (-217.61, 0.2, None),  # 10
        (53.188, 2.93, 1.58913),
        (-17.646, d12, None),
        (-65.727, 2.67, 1.58547),
        (-26.395, 2.61, None),
        (-10.955, 1.5, 1.6968),  # 15
        (-768.581, d16, None),  # 16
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
print(json.dumps(out))
