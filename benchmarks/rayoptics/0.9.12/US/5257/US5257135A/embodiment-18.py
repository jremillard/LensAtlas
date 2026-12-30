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
    1: (1.0, 11.81, 7.0, 41.414498),
    2: (6.099, 6.506, 3.0, 51.71702),
    3: (12.334, 1.5, 1.0, 57.719388),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 8.7525e-07, -1.2522e-09, 1.7622e-12),
    6: (0.0, -6.2897e-06, 0.0, 0.0),
    8: (0.0, -2.7685e-05, 2.8012e-08, 7.2178e-10),
    9: (0.0, -2.4353e-05, 3.0564e-08, 2.8151e-09),
    10: (0.0, -1.7878e-05, 3.0626e-08, -1.3977e-09),
    11: (0.0, -5.0621e-05, -6.9757e-08, -2.2206e-09),
    13: (0.0, -1.5004e-05, -1.4956e-07, -2.1809e-10),
    15: (0.0, -3.0893e-05, 3.5523e-08, 5.5764e-10),
    16: (0.0, -6.3055e-05, -1.9109e-07, 2.1114e-10),
}  # fmt: skip


def rows(d5, d11, d12, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (71.675, 1.2, 1.84666),  # 1
        (42.0, 5.0, 1.67),
        (125.852, 0.1, None),
        (26.552, 5.0, 1.6968),
        (78.114, d5, None),  # 5
        (45.0, 1.7, 1.7725),
        (10.502, 6.0, None),
        (1009.448, 2.5, 1.72),
        (22.719, 1.5, None),
        (32.155, 2.5, 1.84666),  # 10
        (161.42, d11, None),
        (0.0, d12, None),
        (16.164, 8.0, 1.5168),
        (-13.0, 2.0, 1.65446),
        (-22.97, 1.336, None),  # 15
        (41.902, 3.83, 1.84666),
        (23.835, d17, None),  # 17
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
