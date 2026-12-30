"""Zoom lens, 12 elements, 29.1 to 68.17 mm, f/3.6 to 4.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d18, d24
    1: (3.0, 14.506, 6.446822),
    2: (14.198, 7.206, 20.967249),
    3: (26.49, 1.614, 39.340034),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 2.2286e-05, 9.7844e-08, 2.9158e-10, 4.8489e-12),
}  # fmt: skip


def rows(d6, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (-800.0, 2.3, 1.834),  # 1
        (36.57, 2.099, None),
        (39.897, 5.51, 1.51633),
        (-597.969, 0.2, None),
        (49.018, 5.558, 1.6223),  # 5
        (-117.434, d6, None),
        (-52.214, 1.3, 1.72916),
        (16.799, 3.26, None),
        (23.685, 3.647, 1.78472),
        (-43.345, 1.825, None),  # 10
        (0.0, 5.801, None),
        (-19.169, 1.308, 1.78472),
        (20.527, 5.278, 1.58913),
        (-24.131, 0.2, None),
        (105.845, 5.156, 1.51633),  # 15
        (-21.946, 0.199, None),
        (-76.006, 3.707, 1.51633),
        (-23.836, d18, None),
        (-44.045, 3.5, 1.80518),
        (-25.625, 0.2, None),  # 20
        (-60.581, 1.88, 1.7725),
        (-2605.015, 6.46, None),
        (-18.782, 2.1, 1.72916),
        (-112.63, d24, None),  # 24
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
