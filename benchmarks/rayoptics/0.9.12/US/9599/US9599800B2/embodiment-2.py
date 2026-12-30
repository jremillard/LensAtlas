"""Zoom lens, 12 elements, 4.38 to 189.5 mm, f/3.51 to 6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d12, d19, d21, d25
    1: (0.8, 30.4, 7.86, 2.85, 3.0, 6.39),
    2: (15.56, 9.59, 6.47, 4.31, 3.92, 13.23),
    3: (59.68, 1.41, 0.49, 11.18, 18.91, 4.55),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.278153, -8.15659e-05, -3.38954e-06, -3.59757e-08),
    14: (0.0, 0.000105237, -5.31712e-06, 0.0),
    17: (0.0, -2.91488e-05, -1.81455e-06, 0.0),
    18: (0.0, -3.1136e-05, 2.09343e-07, 0.0),
    20: (-0.274527, 2.28656e-05, 0.0, 0.0),
    21: (1.00918, 5.25368e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (102.91, 1.2, 1.834),  # 1
        (44.379, 4.52, 1.497),
        (-154.372, 0.05, None),
        (36.679, 3.05, 1.48749),
        (114.342, d5, None),  # 5
        (511.353, 0.6, 1.83481),
        (7.746, 4.4, None),
        (-20.292, 0.5, 1.804),
        (45.085, 0.05, None),
        (19.048, 1.93, 1.94595),  # 10
        (1484.667, d11, None),
        (0.0, d12, None),
        (8.626, 2.75, 1.4971),
        (-37.442, 2.59, None),
        (26.631, 0.4, 1.8061),  # 15
        (8.839, 0.91, None),
        (16.419, 1.88, 1.4971),
        (-20.554, 1.6, None),
        (0.0, d19, None),
        (-31.14, 0.7, 1.5316),  # 20
        (26.925, d21, None),
        (16.993, 2.9, 1.5316),
        (-20.141, 0.3, None),
        (-24.266, 0.7, 1.6354),
        (-59.034, d25, None),  # 25
        (0.0, 1.0, 1.51633),
        (0.0, 0.53, None),  # 27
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
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
print(json.dumps(out))
