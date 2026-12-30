"""Zoom lens, 15 elements, 10.51 to 107.09 mm, f/3.35 to 5.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.53  # no value depends on it

POSITIONS = {  # d5, d13, d21, d28, d34
    1: (1.3, 23.5921, 5.9544, 8.3, 0.500568),
    2: (11.2697, 9.2365, 3.111, 26.008, 0.5085),
    3: (25.3549, 3.2698, 1.3154, 45.1954, 0.5237),
    4: (31.7795, 1.3001, 0.565, 47.9808, 0.527715),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.1157, -2.7498e-05, -2.8064e-07, 6.4186e-10, -1.9058e-11),
    21: (0.703, -4.9158e-05, -5.5488e-07, 3.6881e-09, -4.8249e-11),
    23: (7.2691, 0.00019959, 1.2361e-06, -1.5916e-08, 4.919e-10),
}  # fmt: skip


def rows(d5, d13, d21, d28, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (55.4028, 1.2, 1.94594),  # 1
        (42.5677, 4.59, 1.497),
        (-537.4198, 0.5, None),
        (39.0113, 2.7, 1.6516),
        (77.6461, d5, None),  # 5
        (-9534.4885, 1.0, 1.75512),
        (12.2599, 3.46, None),
        (-103.9466, 0.85, 1.755),
        (13.9339, 0.1, None),
        (14.7452, 3.9, 1.8081),  # 10
        (-51.2284, 0.55, None),
        (-30.6653, 0.85, 1.72916),
        (44.9463, d13, None),
        (0.0, 0.5, None),
        (20.3442, 3.0, 1.603),  # 15
        (-24.9534, 0.99, None),
        (124.7047, 3.06, 1.497),
        (-11.8805, 0.8, 1.883),
        (-127.4333, 1.3, None),
        (-10.9126, 1.0, 1.8061),  # 20
        (-15.6425, d21, None),
        (19.0172, 3.5, 1.60602),
        (-22.3445, 0.55, None),
        (21.0004, 2.73, 1.603),
        (-27.6886, 0.83, 1.7725),  # 25
        (12.7364, 11.97, None),
        (55.9442, 2.3, 1.497),
        (-49.2311, d28, None),
        (0.0, 1.0, 1.5168),
        (0.0, 1.5, None),  # 30
        (0.0, 1.87, 1.5168),
        (0.0, 0.4, None),
        (0.0, 0.7, 1.5168),
        (0.0, d34, None),  # 34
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
