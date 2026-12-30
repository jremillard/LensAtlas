"""Zoom lens, 12 elements, 1 to 16.1 mm, f/1.65 to 2.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d18, d29
    1: (0.16, 7.02, 4.11, 0.470436),
    2: (5.37, 1.81, 3.11, 1.471353),
    3: (6.84, 0.34, 4.16, 0.429916),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (22.4174, -0.00623144, -0.000105546, -1.73115e-05),
    19: (0.510561, -0.00344827, 4.58683e-05, -1.23288e-05),
}  # fmt: skip


def rows(d5, d13, d18, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (14.274, 0.3, 1.84666),  # 1
        (7.309, 1.01, 1.603112),
        (-76.524, 0.04, None),
        (6.599, 0.58, 1.696797),
        (17.369, d5, None),  # 5
        (8.182, 0.16, 1.882997),
        (1.559, 0.67, None),
        (-6.012, 0.14, 1.882997),
        (10.283, 0.11, None),
        (3.1, 0.55, 1.84666),  # 10
        (-6.133, 0.05, None),
        (-4.154, 0.14, 1.772499),
        (10.551, d13, None),
        (0.0, 0.66, None),
        (-3.512, 0.18, 1.772499),  # 15
        (-15.411, 0.32, None),
        (11.773, 0.81, 1.583126),
        (-3.512, d18, None),
        (5.06, 0.67, 1.583126),
        (-25.181, 0.3, None),  # 20
        (13.185, 0.18, 1.84666),
        (4.105, 0.78, 1.48749),
        (-5.634, 0.35, None),
        (0.0, 0.35, 1.51633),
        (0.0, 0.71, None),  # 25
        (0.0, 0.24, 1.55),
        (0.0, 3.54, 1.58913),
        (0.0, 0.42, 1.52),
        (0.0, d29, None),  # 29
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
