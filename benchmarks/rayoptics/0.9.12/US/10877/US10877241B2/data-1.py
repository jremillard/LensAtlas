"""Zoom lens, 17 elements, 72.1 to 194.99 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d26, d28, d32
    1: (6.26, 9.28, 9.26, 7.95, 13.85, 17.93, 13.337313),
    2: (41.78, 7.16, 12.59, 4.62, 8.82, 17.11, 21.298916),
    3: (66.27, 2.33, 16.02, 1.18, 1.36, 21.65, 29.066521),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.02194e-06, 1.17568e-09, 3.55948e-13, 0.0),
    31: (-0.920301, 3.8528e-06, -4.23759e-09, 2.33288e-11, -5.19248e-14),
    32: (0.0, -7.1242e-07, -2.8146e-09, 8.93827e-12, -2.50517e-14),
}  # fmt: skip


def rows(d6, d11, d14, d17, d26, d28, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (100.939, 7.87, 1.497),  # 1
        (607.683, 0.2, None),
        (110.004, 2.7, 1.6134),
        (53.49, 0.1, None),
        (53.73, 12.43, 1.43875),  # 5
        (3390.259, d6, None),
        (-1019.669, 1.4, 1.59522),
        (67.179, 3.69, None),
        (-87.581, 1.4, 1.76385),
        (46.336, 4.29, 1.85478),  # 10
        (332.483, d11, None),
        (0.0, 0.5, None),
        (55.423, 7.62, 1.497),
        (-81.526, d14, None),
        (-35.517, 1.5, 1.5927),  # 15
        (67.83, 4.02, 1.84666),
        (-152.316, d17, None),
        (135.33, 1.5, 2.0509),
        (38.052, 8.7, 1.497),
        (-40.283, 1.06, None),  # 20
        (-31.42, 1.5, 1.90043),
        (-42.308, 0.2, None),
        (77.449, 7.14, 1.48749),
        (-50.845, 0.2, None),
        (54.91, 4.18, 1.72916),  # 25
        (361.257, d26, None),
        (122.37, 1.1, 1.59349),
        (25.095, d28, None),
        (-113.404, 3.48, 1.85478),
        (-46.768, 6.58, None),  # 30
        (-23.188, 2.0, 1.58313),
        (-73.788, d32, None),  # 32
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
