"""Zoom lens, 6 elements, 36.054 to 67.897 mm, f/4.4 to 8.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (10.006, 11.23605),
    2: (5.435, 24.64675),
    3: (2.104, 43.05089),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (1.05871, -0.000126916, -1.65443e-06, 6.28168e-08, -1.25613e-09),
    11: (0.62211, -4.37016e-05, -1.04869e-06, 1.0689e-08, -1.65428e-10),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (9.972, 1.86, 1.51823),  # 1
        (14.091, 1.47, None),
        (-13.97, 1.0, 1.84666),
        (-35.184, 1.06, None),
        (-24.61, 1.35, 1.48749),  # 5
        (-21.717, 0.1, None),
        (47.874, 2.36, 1.54814),
        (-12.981, 0.5, None),
        (0.0, d9, None),
        (-37.549, 2.69, 1.58144),  # 10
        (-16.935, 3.44, None),
        (-9.728, 1.5, 1.7725),
        (-49.311, d13, None),  # 13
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
