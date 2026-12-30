"""Zoom lens, 17 elements, 16.48 to 131.27 mm, f/3.5 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.82  # no value depends on it

POSITIONS = {  # d6, d16, d24, d30
    1: (2.1, 25.95, 4.68, 39.372),
    2: (32.8, 9.85, 2.41, 63.52),
    3: (61.87, 3.06, 1.49, 76.064),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 2.2678e-05, -4.9468e-08, 6.5495e-11),
    19: (0.0, -2.8095e-06, 0.0, 0.0),
    27: (0.0, -3.9652e-05, -7.4562e-08, -5.7795e-10),
}  # fmt: skip


def rows(d6, d16, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (135.739, 2.2, 1.84666),  # 1
        (75.977, 0.23, None),
        (77.159, 7.7, 1.497),
        (-3283.505, 0.2, None),
        (62.945, 5.37, 1.7725),  # 5
        (151.258, d6, None),
        (124.403, 0.1, 1.527),
        (65.008, 1.1, 1.835),
        (12.786, 7.23, None),
        (-34.461, 1.5, 1.82123),  # 10
        (78.832, 0.11, None),
        (36.104, 4.77, 1.84666),
        (-30.189, 0.5, None),
        (-24.634, 1.0, 1.82955),
        (-571.302, 2.2, 1.80518),  # 15
        (-156.983, d16, None),
        (19.297, 3.44, 1.4875),
        (-56.037, 0.5, None),
        (24.853, 3.19, 1.48749),
        (-26.657, 1.2, 1.83312),  # 20
        (121.075, 2.0, None),
        (-50.018, 1.69, 1.80518),
        (-20.283, 0.8, 1.804),
        (85.511, d24, None),
        (46.496, 4.01, 1.4875),  # 25
        (-22.068, 0.5, None),
        (781.528, 2.3, 1.60276),
        (-39.535, 0.0, None),
        (-40.57, 1.0, 1.84617),
        (-580.231, d30, None),  # 30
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
