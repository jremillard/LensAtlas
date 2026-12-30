"""Zoom lens, 13 elements, 11 to 22 mm, f/4 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.55  # no value depends on it

POSITIONS = {  # d6, d20, d22, d24
    1: (20.48, 1.3, 7.77, 11.06),
    2: (10.13, 1.73, 7.34, 16.81),
    3: (3.0, 1.9, 7.17, 25.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.47384, 7.343e-06, -1.2623e-07, 1.8138e-09, -9.1816e-12),
}  # fmt: skip


def rows(d6, d20, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (30.452, 2.3, 1.7725),  # 1
        (8.896, 8.59, None),
        (-64.867, 1.2, 1.7725),
        (19.876, 2.78, None),
        (25.154, 3.91, 1.738),  # 5
        (-83.477, d6, None),
        (-94.28, 1.21, 1.834),
        (-36.82, 3.5, None),
        (0.0, 2.0, None),
        (12.993, 4.68, 1.51823),  # 10
        (-10.954, 0.8, 1.834),
        (19.514, 0.4, None),
        (13.843, 4.02, 1.48749),
        (-13.973, 0.15, None),
        (-63.398, 3.49, 1.76182),  # 15
        (-8.985, 0.8, 1.834),
        (-25.03, 0.15, None),
        (30.854, 5.63, 1.497),
        (-8.1, 0.8, 1.883),
        (-43.415, d20, None),  # 20
        (62.117, 0.8, 1.834),
        (16.329, d22, None),
        (50.797, 2.55, 1.48749),
        (-419.766, d24, None),  # 24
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
