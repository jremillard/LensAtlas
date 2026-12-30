"""Zoom lens, 12 elements, 1 to 28.143 mm, f/3.49 to 7.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d19, d21, d25
    1: (0.16238, 6.44128, 0.34196, 2.19548, 0.191843),
    2: (4.1465, 1.8658, 3.11922, 1.34083, 0.192228),
    3: (7.53733, 0.38271, 2.51099, 3.71641, 0.192088),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 0.00153111, -0.000529962, 2.79967e-05),
    13: (0.0353, -0.00940131, 0.0, 0.0),
    14: (0.0, 0.016637, 0.00170818, 0.0),
    21: (0.0, -7.27088e-05, 0.0, 0.0),
    22: (1.6984, -0.00438768, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (12.48687, 0.2144, 1.85026),  # 1
        (6.20885, 0.74474, 1.497),
        (895.84648, 0.02257, None),
        (7.23066, 0.57548, 1.60311),
        (296.15291, d5, None),  # 5
        (-59.4401, 0.13541, 1.7433),
        (1.40642, 0.8621, None),
        (-3.11726, 0.12412, 1.7725),
        (9.19918, 0.04514, None),
        (3.73558, 0.36109, 1.94595),  # 10
        (41.38655, d11, None),
        (0.0, 0.15798, None),
        (1.69538, 0.4965, 1.59201),
        (-7.40012, 0.02257, None),
        (1.43543, 0.45136, 1.497),  # 15
        (-17.71365, 0.09027, 1.881),
        (1.18114, 0.15798, None),
        (3.80264, 0.33852, 1.497),
        (-4.73674, d19, None),
        (4.51978, 0.15798, 1.4971),  # 20
        (1.6759, d21, None),
        (2.36964, 0.55292, 1.5311),
        (-14.37779, 0.13992, None),
        (0.0, 0.18054, 1.5168),
        (0.0, d25, None),  # 25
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
