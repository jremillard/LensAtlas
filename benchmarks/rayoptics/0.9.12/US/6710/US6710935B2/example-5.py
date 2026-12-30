"""Zoom lens, 7 elements, 39.001 to 120.958 mm, f/5.96 to 12.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d13
    1: (2.65, 12.97, 9.721142),
    2: (6.02, 7.43, 27.587048),
    3: (12.37, 1.85, 57.059528),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -1.59412e-05, -1.83764e-05, 1.32295e-06, -6.73809e-08, 8.48598e-10),
    8: (0.0, 0.000104507, -2.26564e-05, 1.92669e-06, -1.01402e-07, 1.74362e-09),
    10: (0.0, 0.000173069, -6.89901e-07, 3.63145e-08, -2.12637e-09, 2.62176e-11),
    11: (0.0, 2.54833e-05, 1.97264e-06, -8.39671e-08, 5.62363e-10, 1.83578e-12),
}  # fmt: skip


def rows(d3, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (21.155, 3.43, 1.497),  # 1
        (-48.151, 1.0, 1.84666),
        (-101.27, d3, None),
        (-11.713, 1.0, 1.788),
        (8.716, 3.18, 1.54814),  # 5
        (-31.23, 0.27, None),
        (30.728, 2.99, 1.58313),
        (-9.846, 0.8, None),
        (0.0, d9, None),
        (-28.558, 2.5, 1.58423),  # 10
        (-26.035, 4.32, None),
        (-8.738, 1.5, 1.741),
        (-26.93, d13, None),  # 13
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
