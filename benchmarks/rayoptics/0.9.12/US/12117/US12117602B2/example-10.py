"""Camera lens, 12 elements, 0.75 mm, f/3.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.038  # no value depends on it

POSITIONS = {  # object distance, d6, d8
    1: (20.0, 0.40585, 0.96324),
    2: (2.7, 0.95462, 0.41446),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.2119, 0.0, 0.0095398, -0.0086284, -0.012475, -0.00040707),
    7: (-13.9021, -0.030044, -0.055844, 0.0, 0.0, 0.0),
    8: (-33.7333, -0.05513, -0.015208, -0.019281, 0.0, 0.0),
    22: (0.0, -0.011313, 0.0, 0.0, 0.0, 0.0),
    23: (0.0, 0.012548, -0.00013517, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d8):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.25, 1.883),  # 1
        (1.3766, 0.5408, None),
        (0.0, 0.4, 1.494),
        (0.0, 0.1, None),
        (-8.1026, 0.435, 1.883),  # 5
        (2.8146, d6, None),
        (2.6512, 0.4886, 1.51633),
        (4.1408, d8, None),
        (-10.0924, 0.7107, 1.816),
        (5.6745, 0.6175, 1.54814),  # 10
        (-3.276, 0.1, None),
        (0.0, 0.1, None),
        (1.7391, 0.8527, 1.69895),
        (-1.9645, 0.2891, 1.816),
        (1.8083, 0.2, None),  # 15
        (3.4408, 0.7985, 1.497),
        (-1.9495, 0.25, 1.883),
        (-4.8688, 0.1, None),
        (4.144, 0.8767, 1.497),
        (-1.7027, 0.25, 1.84666),  # 20
        (-6.8733, 0.1, None),
        (5.6133, 0.8858, 1.497),
        (-2.3, 0.65, None),
        (0.0, 0.2, 1.51633),
        (0.0, 0.18, None),  # 25
        (0.0, 4.3, 1.63854),
        (0.0, 0.35, 1.51633),
        (0.0, 0.0531, None),  # 28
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
