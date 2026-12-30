"""Zoom projection lens, 14 elements, focal length 1 to 1.59, f/1.62 to 2.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d13, d15, d24, d28
    1: (1.25, 1.82, 0.13, 0.03, -0.006299994),
    2: (0.59, 1.28, 0.78, 0.58, -0.01259176),
    3: (0.38, 0.88, 1.08, 0.88, -0.002227772),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    3: (30.925, 0.003795, 0.1759, 0.1129, -0.5025, 0.5367, -0.1137, -0.2017, 0.06875, 0.09897, -0.01222, -0.06378, 0.02627),
    4: (-63.916, -0.001521, 0.3194, -0.488, 0.8029, -0.7294, -0.001474, 0.3815, 0.01427, -0.1828, -0.03439, 0.0812, -0.01523),
    16: (0.0, 0.0, -0.1917, 0.0, 0.2644, -0.4352, 0.0, 0.3352, 0.0, 0.0, 0.0, 0.0, 0.0),
    17: (0.0, 0.0, -0.1464, 0.0, 0.2439, -0.3889, 0.0, 0.2433, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d13, d15, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (3.359, 0.13, 1.5891),  # 1
        (1.575, 0.4, None),
        (-70.26, 0.21, 1.491),
        (6.821, 0.31, None),
        (4.788, 0.1, 1.4875),  # 5
        (1.894, 0.47, None),
        (-2.757, 0.09, 1.4875),
        (6.739, d8, None),
        (29.228, 0.21, 1.834),
        (-6.387, 0.02, None),  # 10
        (3.53, 0.47, 1.834),
        (-3.381, 0.1, 1.8467),
        (-23.25, d13, None),
        (2.719, 0.2, 1.5891),
        (-9.973, d15, None),  # 15
        (-15.502, 0.1, 1.8035),
        (2.113, 0.16, None),
        (-9.189, 0.17, 1.4875),
        (-1.913, 0.03, None),
        (-1.516, 0.07, 1.7552),  # 20
        (2.213, 0.4, 1.497),
        (-2.146, 0.16, None),
        (11.554, 0.39, 1.7234),
        (-2.134, d24, None),
        (6.484, 0.28, 1.5891),  # 25
        (-4.808, 0.78, None),
        (0.0, 1.65, 1.5163),
        (0.0, d28, None),  # 28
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
