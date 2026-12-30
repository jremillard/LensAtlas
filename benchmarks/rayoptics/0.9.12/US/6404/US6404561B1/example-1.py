"""Zoom lens, 11 elements, 7.17 to 27.44 mm, f/2.98 to 3.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.36  # no value depends on it

POSITIONS = {  # d5, d11, d15, d21, d23
    1: (0.9, 10.832, 2.298, 5.406, 2.442314),
    2: (10.875, 3.527, 0.3, 9.036, 2.411448),
    3: (14.065, 1.5, 0.3, 9.816, 2.402182),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 5.5964e-05, -1.3119e-06, -1.8275e-07),
    11: (0.0, 5.2847e-05, -1.0695e-06, -1.8285e-07),
    18: (0.0, 0.00073476, -2.0772e-05, -1.2834e-07),
    19: (0.0, 0.0016025, 5.8744e-06, 1.5147e-07),
}  # fmt: skip


def rows(d5, d11, d15, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (41.634, 1.1, 1.8335),  # 1
        (25.936, 3.78, 1.7545),
        (131.591, 0.1, None),
        (19.149, 3.089, 1.4931),
        (48.179, d5, None),  # 5
        (26.434, 0.75, 1.7545),
        (5.738, 3.604, None),
        (-16.645, 0.65, 1.6968),
        (13.081, 0.5, None),
        (11.585, 2.5, 1.84506),  # 10
        (81.076, d11, None),
        (0.0, 1.0, None),
        (43.905, 2.09, 1.72916),
        (-8.586, 0.7, 1.85),
        (-39.965, d15, None),  # 15
        (6.982, 3.5, 1.58913),
        (53.652, 1.472, None),
        (-329.1, 1.859, 1.84506),
        (15.146, 1.2, None),
        (8.679, 2.65, 1.48749),  # 20
        (125.894, d21, None),
        (0.0, 3.0, 1.5168),
        (0.0, d23, None),  # 23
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
