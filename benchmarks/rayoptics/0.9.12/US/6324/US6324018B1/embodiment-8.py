"""Zoom lens, 16 elements, 28.934 to 290.539 mm, f/4.92 to 7.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d31
    1: (0.901, 22.456, 15.382, 38.354444),
    2: (21.925, 10.009, 4.914, 76.508238),
    3: (37.122, 1.3, 0.9, 135.624649),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, 6.8864e-06, 3.3614e-08, -3.8567e-11, 2.7544e-13),
    30: (0.0, -2.6563e-05, -5.0446e-08, 1.5473e-10, -1.0337e-12),
}  # fmt: skip


def rows(d5, d14, d21, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (102.855, 2.8, 1.84666),  # 1
        (61.389, 7.601, 1.48749),
        (-343.177, 0.1, None),
        (42.398, 5.5, 1.48749),
        (155.813, d5, None),  # 5
        (116.199, 1.6, 1.7725),
        (15.765, 5.2, None),
        (-48.535, 1.3, 1.7725),
        (82.033, 0.1, None),
        (32.739, 4.65, 1.80518),  # 10
        (-27.082, 1.0, 1.788),
        (-327.84, 2.008, None),
        (-28.723, 1.2, 1.804),
        (-130.482, d14, None),
        (0.0, 0.65, None),  # 15
        (60.65, 4.0, 1.497),
        (-42.679, 0.12, None),
        (35.029, 3.8, 1.48749),
        (-161.903, 1.756, None),
        (-46.456, 1.25, 1.84666),  # 20
        (-194.714, d21, None),
        (28.352, 4.7, 1.497),
        (93.251, 3.275, None),
        (164.247, 1.65, 1.7725),
        (55.758, 1.0, None),  # 25
        (35.584, 3.7, 1.51823),
        (86.289, 0.15, None),
        (34.73, 4.4, 1.54814),
        (-262.65, 2.411, None),
        (-49.144, 1.5, 1.83481),  # 30
        (161.383, d31, None),  # 31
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
