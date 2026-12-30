"""Zoom lens, 25 elements, 7.57 to 147.7 mm, f/2.23 to 2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 30
EPD = 0.38  # no value depends on it

POSITIONS = {  # d18, d24, d26, d29, d50
    1: (1.63, 3.66, 65.09, 10.05, 10.842272),
    2: (46.72, 3.46, 14.93, 15.32, 10.847604),
    3: (67.91, 3.25, 7.35, 1.92, 10.873639),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.00026, 8.175288e-07, -2.752142e-10, -3.421095e-12, -6.860909e-15),
}  # fmt: skip


def rows(d18, d24, d26, d29, d50):
    """Surfaces 1 to 50: radius (0 is flat), thickness, index."""
    return [
        (-1809.294, 2.1, 1.7725),  # 1
        (83.816, 18.39, None),
        (-250.298, 1.9, 1.7725),
        (306.78, 1.0, None),
        (132.138, 7.68, 1.84665),  # 5
        (1046.83, 1.48, None),
        (369.891, 7.22, 1.43387),
        (-258.246, 18.49, None),
        (332.82, 2.0, 1.84665),
        (94.838, 0.43, None),  # 10
        (99.484, 13.72, 1.5924),
        (-215.699, 0.2, None),
        (149.825, 7.81, 1.43387),
        (-814.264, 0.2, None),
        (115.872, 8.77, 1.43387),  # 15
        (0.0, 0.2, None),
        (77.695, 6.77, 1.5924),
        (179.62, d18, None),
        (42.017, 1.2, 1.816),
        (17.881, 4.13, None),  # 20
        (61.266, 1.94, 1.816),
        (45.342, 3.09, None),
        (-43.656, 1.2, 1.816),
        (25.625, d24, None),
        (34.163, 3.59, 1.84665),  # 25
        (-404.832, d26, None),
        (-28.307, 1.0, 1.7725),
        (48.469, 2.58, 1.80517),
        (-152.308, d29, None),
        (0.0, 2.16, None),  # 30
        (111.736, 4.61, 1.53171),
        (-40.626, 0.2, None),
        (57.672, 3.55, 1.5168),
        (-216.44, 0.3, None),
        (42.466, 6.25, 1.497),  # 35
        (-42.466, 1.7, 1.79951),
        (51.154, 1.0, None),
        (116.219, 4.04, 1.51454),
        (-48.925, 0.3, None),
        (24.189, 7.19, 1.48749),  # 40
        (-48.915, 1.5, 1.8348),
        (18.399, 3.09, None),
        (29.567, 7.58, 1.5168),
        (-21.373, 1.5, 1.816),
        (273.771, 0.15, None),  # 45
        (47.131, 7.47, 1.51741),
        (-24.002, 0.0, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, d50, None),  # 50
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
