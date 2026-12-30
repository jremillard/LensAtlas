"""Zoom lens, 8 elements, 38 to 104.035 mm, f/6.75 to 15.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d9, d15
    1: (2.0, 0.63101, 7.83743, 8.003675),
    2: (3.43786, 1.96829, 3.43691, 30.279406),
    3: (6.16123, 0.7, 1.55072, 51.792195),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.303e-06, -1.4892e-06, 8.6811e-08, -1.1354e-09),
    9: (0.0, 0.00015717, 4.3159e-06, -8.1577e-07, 2.4927e-08),
    10: (0.0, 4.1125e-05, 1.801e-06, -4.585e-08, 2.1417e-09),
    14: (0.0, 8.8083e-05, 5.1072e-07, -3.1372e-09, 2.605e-11),
}  # fmt: skip


def rows(d3, d6, d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (7.9613, 2.75, 1.48749),  # 1
        (-42.4257, 1.0, 1.788),
        (22.6076, d3, None),
        (-9.1654, 1.2378, 1.80518),
        (-9.7747, 0.6128, None),  # 5
        (0.0, d6, None),
        (11.7299, 0.55, 1.7725),
        (6.6769, 2.9797, 1.53996),
        (530.414, d9, None),
        (-7.9278, 1.1, 1.788),  # 10
        (-28.7936, 0.1, None),
        (-32.679, 2.54, 1.72151),
        (-13.8121, 1.3496, None),
        (-10.7456, 1.1, 1.72916),
        (-19.0477, d15, None),  # 15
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
