"""Zoom lens, 9 elements, 28.8 to 82.5 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d12, d17
    1: (1.0, 11.811, 7.0, 41.418934),
    2: (6.099, 6.506, 3.0, 51.721914),
    3: (12.333, 1.5, 1.0, 57.727443),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 8.7409e-07, -1.3311e-09, 1.9402e-12),
    6: (0.0, -6.2856e-06, 0.0, 0.0),
    8: (0.0, -2.7796e-05, 2.9925e-08, 7.4042e-10),
    9: (0.0, -2.4344e-05, 3.1219e-08, 2.8284e-09),
    10: (0.0, -1.7966e-05, 3.1608e-08, -1.4104e-09),
    11: (0.0, -5.0795e-05, -7.0049e-08, -2.2029e-09),
    13: (0.0, -1.4991e-05, -1.5254e-07, -2.342e-10),
    15: (0.0, -3.1119e-05, 2.9796e-08, 5.6235e-10),
    16: (0.0, -6.3314e-05, -1.9189e-07, 1.7923e-10),
}  # fmt: skip


def rows(d5, d11, d12, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (71.567, 1.2, 1.84666),  # 1
        (42.0, 5.0, 1.67),
        (125.805, 0.1, None),
        (26.527, 5.0, 1.6968),
        (77.715, d5, None),  # 5
        (45.0, 1.7, 1.7725),
        (10.494, 6.0, None),
        (1028.362, 2.5, 1.72),
        (22.712, 1.5, None),
        (32.159, 2.5, 1.84666),  # 10
        (163.091, d11, None),
        (0.0, d12, None),
        (16.164, 8.0, 1.5168),
        (-13.0, 2.0, 1.65446),
        (-22.981, 1.336, None),  # 15
        (41.898, 3.83, 1.84666),
        (23.841, d17, None),  # 17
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
