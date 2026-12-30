"""Zoom lens, 10 elements, 46 to 78 mm, f/4 to 6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d20
    1: (13.45, 17.68),
    2: (9.3, 28.51),
    3: (3.05, 56.18),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, 1.267e-05, 3.698e-08, 1.141e-10),
}  # fmt: skip


def rows(d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (145.229, 2.0, 1.58695),  # 1
        (18.75, 5.07, None),
        (100.0, 3.0, 1.49),
        (-223.666, 0.1, None),
        (43.878, 2.8, 1.51434),  # 5
        (93.004, 5.36, None),
        (20.247, 3.2, 1.62195),
        (27.408, 9.39, None),
        (0.0, 1.5, None),
        (35.14, 3.18, 1.51633),  # 10
        (-33.981, 1.4, 1.80518),
        (239.617, 1.0, None),
        (649.0, 2.2, 1.73077),
        (-30.65, d14, None),
        (-120.844, 4.23, 1.60188),  # 15
        (-22.059, 1.12, None),
        (-27.94, 1.6, 1.78),
        (-72.435, 4.53, None),
        (-18.321, 2.0, 1.7725),
        (-93.983, d20, None),  # 20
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
