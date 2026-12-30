"""Zoom lens, 12 elements, 14.36 to 140.5 mm, f/3.5 to 4.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.72  # no value depends on it

POSITIONS = {  # d5, d13, d16, d18, d23
    1: (0.9, 14.169, 1.14, 18.0, 32.549288),
    2: (21.625, 6.44, 9.5, 12.253, 41.36832),
    3: (35.0, 1.122, 43.063, 0.15, 39.992177),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.356e-05, -2.7838e-08, 2.7765e-10, 0.0),
    8: (0.0, -1.8704e-05, -4.2196e-08, -1.5662e-09, 5.1874e-12),
    15: (0.0, -5.0036e-05, -7.7701e-08, 3.3163e-10, -8.6465e-13),
    16: (0.0, -3.6933e-06, -1.6996e-08, -4.5515e-10, 2.6501e-12),
    22: (0.0, -1.4727e-05, 1.8739e-08, -8.4912e-10, -3.0859e-13),
    23: (0.0, 1.5156e-05, 2.186e-08, -9.308e-10, 0.0),
}  # fmt: skip


def rows(d5, d13, d16, d18, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (91.455, 1.0, 1.84666),  # 1
        (48.394, 8.3, 1.60311),
        (-475.695, 0.1, None),
        (39.058, 4.7, 1.497),
        (173.878, d5, None),  # 5
        (249.686, 0.85, 1.8044),
        (15.55, 5.378, None),
        (-37.13, 0.85, 1.7725),
        (27.693, 0.1, None),
        (25.326, 4.7, 1.84666),  # 10
        (-33.814, 3.393, None),
        (-20.408, 0.75, 1.6968),
        (47.449, d13, None),
        (0.0, 0.85, None),
        (18.878, 3.75, 1.497),  # 15
        (-22.392, d16, None),
        (-50.167, 0.75, 1.6516),
        (81.16, d18, None),
        (26.65, 4.98, 1.497),
        (-36.101, 0.7, 1.72151),  # 20
        (167.248, 0.1, None),
        (38.733, 3.299, 1.497),
        (-43.922, d23, None),  # 23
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
