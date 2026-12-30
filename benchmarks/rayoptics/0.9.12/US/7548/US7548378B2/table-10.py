"""Zoom projection lens, 14 elements, 15.95 to 30.88 mm, f/2.29 to 3.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d11, d13, d24, d28
    1: (1.12, 2.77, 26.33, 34.0, 0.5021178),
    2: (6.41, 2.73, 12.25, 42.83, 0.5009818),
    3: (3.91, 2.63, 0.79, 56.89, 0.4944993),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0796038, 3.97652e-05, -1.14829e-07, 1.25128e-09, -7.25279e-12, 2.31217e-14),
    19: (8.42575, 2.56255e-05, 1.41394e-08, -2.1301e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d11, d13, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (125.374, 2.38, 1.48749),  # 1
        (-400.0, d2, None),
        (84.321, 2.0, 1.8061),
        (13.466, 6.83, None),
        (-25.35, 1.5, 1.67003),  # 5
        (41.963, 3.71, 1.7552),
        (-26.795, 1.96, None),
        (-12.935, 1.4, 1.8042),
        (-32.918, 0.2, None),
        (-168.775, 2.35, 1.48749),  # 10
        (-34.504, d11, None),
        (-228.61, 2.32, 1.54814),
        (-37.524, d13, None),
        (25.334, 5.73, 1.497),
        (-60.057, 0.2, None),  # 15
        (88.405, 2.0, 1.48749),
        (400.0, 5.94, None),
        (-28.722, 4.35, 1.8061),
        (-68.9, 5.69, None),
        (-269.761, 3.83, 1.58144),  # 20
        (-25.902, 0.2, None),
        (-400.0, 1.4, 1.801),
        (21.188, 6.98, 1.497),
        (-36.008, d24, None),
        (-100.0, 3.0, 1.7725),  # 25
        (-44.0, 0.66, None),
        (0.0, 3.0, 1.48745),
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
