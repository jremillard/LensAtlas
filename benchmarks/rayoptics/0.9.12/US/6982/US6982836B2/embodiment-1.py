"""Zoom lens, 12 elements, 5.94 to 56.6 mm, f/2.9 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d12, d15, d20, d22
    1: (0.83, 22.1, 13.68, 0.8, 5.67),
    2: (12.82, 10.1, 9.87, 4.61, 5.67),
    3: (21.03, 1.9, 12.78, 1.7, 5.67),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-1.0, -1.0975e-05, 7.4001e-07, 0.0),
    16: (-1.0, -5.8875e-05, 1.1028e-07, -5.7869e-09),
}  # fmt: skip


def rows(d5, d12, d15, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (46.829, 1.4, 1.84666),  # 1
        (27.662, 5.57, 1.497),
        (-174.104, 0.1, None),
        (25.347, 3.72, 1.72916),
        (79.191, d5, None),  # 5
        (34.822, 0.9, 1.883),
        (7.429, 2.81, None),
        (-12.854, 3.39, 1.84666),
        (-5.73, 0.9, 1.883),
        (45.452, 0.34, None),  # 10
        (23.938, 1.87, 1.64769),
        (-41.572, d12, None),
        (13.5, 2.31, 1.497),
        (-14.03, 0.9, 1.61293),
        (-106.309, d15, None),  # 15
        (15.792, 2.22, 1.58913),
        (-38.529, 5.88, None),
        (15.674, 0.9, 1.84666),
        (6.512, 2.32, 1.51742),
        (27.209, d20, None),  # 20
        (0.0, 1.7, 1.51633),
        (0.0, d22, None),  # 22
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
