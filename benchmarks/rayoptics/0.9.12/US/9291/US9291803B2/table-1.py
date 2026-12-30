"""Zoom lens, 11 elements, 2.57 to 63.23 mm, f/1.85 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.13  # no value depends on it

POSITIONS = {  # d5, d11, d12, d18, d21
    1: (0.72, 23.21, 8.64, 2.8, 3.84),
    2: (13.85, 10.08, 1.45, 5.5, 8.33),
    3: (22.6, 1.33, 1.45, 9.2, 4.63),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-8.17469, -0.000969765, 6.3974e-06, -1.97567e-06, 0.0, 0.0),
    9: (46424.1, -0.000270529, -3.02651e-05, -1.02953e-07, 0.0, 0.0),
    13: (-1.08675, 5.93204e-05, -6.20605e-06, 2.62107e-07, -3.38035e-08, 7.22418e-10),
    14: (-65748.1, 0.000322971, 1.14963e-06, 3.75177e-09, -2.56536e-08, 8.07604e-10),
}  # fmt: skip


def rows(d5, d11, d12, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (54.78, 1.0, 1.85478),  # 1
        (21.684, 3.88, 1.59522),
        (-673.059, 0.13, None),
        (23.115, 2.3, 1.883),
        (79.559, d5, None),  # 5
        (596.811, 0.45, 2.001),
        (4.641, 2.92, None),
        (-9.58, 0.6, 1.85135),
        (-876.262, 0.24, None),
        (109.709, 1.65, 1.95906),  # 10
        (-12.462, d11, None),
        (0.0, d12, None),
        (11.067, 1.88, 1.76802),
        (-551.571, 0.14, None),
        (9.804, 3.78, 1.43875),  # 15
        (-9.74, 0.13, None),
        (23.507, 0.42, 2.001),
        (5.41, d18, None),
        (9.177, 3.66, 1.48749),
        (-13.006, 0.42, 2.00069),  # 20
        (-19.696, d21, None),
        (0.0, 1.78, 1.51633),
        (0.0, 1.34, None),  # 23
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
