"""Zoom lens, 7 elements, 28.8 to 54.42 mm, f/3.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (1.4961, 8.643, 7.853838),
    2: (3.6316, 6.3995, 12.701877),
    3: (5.4939, 4.1413, 19.726516),
    4: (7.1302, 2.2442, 28.275365),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (1.6993, 0.000110555, 3.35123e-07, -2.67452e-10, 4.1829e-11),
    11: (-0.9945, 4.7071e-05, 1.43544e-08, -3.11084e-10, 3.43313e-12),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-22.7251, 1.122, 1.834),  # 1
        (-43.6376, 0.125, None),
        (23.3116, 3.74, 1.48749),
        (-33.2582, d4, None),
        (0.0, 2.494, None),  # 5
        (-12.4066, 3.74, 1.48749),
        (-35.0871, 0.436, None),
        (33.3344, 1.87, 1.8061),
        (13.4682, 4.925, 1.6968),
        (-16.6331, d10, None),  # 10
        (-34.8565, 2.494, 1.80518),
        (-31.662, 2.743, None),
        (-13.886, 1.122, 1.6968),
        (193.6885, d14, None),  # 14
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
