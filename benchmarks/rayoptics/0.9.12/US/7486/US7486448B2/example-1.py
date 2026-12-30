"""Zoom lens, 7 elements, 4.71 to 16.98 mm, f/2.89 to 5.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d11, d13, d17
    1: (12.3, 3.22, 4.02, 0.526711),
    2: (3.32, 10.86, 3.67, 0.546922),
    3: (0.79, 19.14, 2.7, 0.581209),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.73311, 4.70062e-05, 1.09574e-06, -1.2488e-08, -1e-10),
    2: (-1.78382, 0.00165677, -8.711e-06, 5.06153e-07, -6.61065e-09),
    6: (-0.313943, -0.00016025, 1.59248e-06, 0.0, -3.5e-08),
}  # fmt: skip


def rows(d4, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (33.382, 1.35, 1.86),  # 1
        (4.471, 2.37, None),
        (8.531, 1.55, 1.92286),
        (15.401, d4, None),
        (0.0, -0.49, None),  # 5
        (4.121, 1.9, 1.76614),
        (6.575, 0.62, 1.72825),
        (3.619, 0.51, None),
        (8.089, 0.5, 1.805181),
        (4.135, 2.2, 1.620411),  # 10
        (-12.553, d11, None),
        (14.99, 1.35, 1.622992),
        (89.039, d13, None),
        (0.0, 0.22, 1.54427),
        (0.0, 0.5, None),  # 15
        (0.0, 0.5, 1.51633),
        (0.0, d17, None),  # 17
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
