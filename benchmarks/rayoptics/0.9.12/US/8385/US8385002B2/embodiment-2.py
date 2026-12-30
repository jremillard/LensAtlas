"""Zoom lens, 12 elements, 18.55 to 53.4 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.93  # no value depends on it

POSITIONS = {  # d3, d9, d11, d18, d22
    1: (0.85, 15.365, 4.147, 4.519, 20.764),
    2: (9.422, 9.027, 4.555, 3.284, 28.285),
    3: (23.523, 2.34, 5.816, 1.894, 42.896),
}

ASPHERES = {  # surface: K, A4, A6
    20: (-1.0, 8.5985e-05, 3.95336e-07),
}  # fmt: skip


def rows(d3, d9, d11, d18, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (53.724, 2.0, 1.80518),  # 1
        (34.435, 6.3, 1.6968),
        (328.432, d3, None),
        (78.396, 1.2, 1.713),
        (10.961, 7.59, None),  # 5
        (-46.07, 1.34, 1.6968),
        (29.175, 0.12, None),
        (19.296, 4.15, 1.80518),
        (75.176, d9, None),
        (50.691, 1.86, 1.6516),  # 10
        (-41.933, d11, None),
        (0.0, 0.1, None),
        (12.516, 3.39, 1.48749),
        (-43.926, 0.6, 1.84666),
        (61.068, 3.76, None),  # 15
        (-196.434, 1.8, 1.70154),
        (-18.007, 0.55, 1.6516),
        (45.182, d18, None),
        (28.582, 3.3, 1.58313),
        (-28.733, 1.73, None),  # 20
        (-25.04, 2.07, 1.80611),
        (-119.822, d22, None),
        (0.0, 2.24, 1.51633),
        (0.0, 0.1, None),  # 24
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
