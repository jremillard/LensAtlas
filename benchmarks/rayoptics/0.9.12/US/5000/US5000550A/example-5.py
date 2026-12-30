"""Zoom lens, 12 elements, 67.95 to 35.93 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d17, d23
    1: (1.0, 16.62, 3.3, 58.352086),
    2: (13.2, 10.01, 9.91, 52.505002),
    3: (37.12, 3.4, 16.52, 46.659447),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, -4.56e-07, 1.01e-06, -1.38e-08, -5.44e-09, 5.6e-10, -1.68e-11, -4.24e-15, 5.64e-15),
}  # fmt: skip


def rows(d6, d13, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (71.545, 2.2, 1.7725),  # 1
        (36.661, 14.68, None),
        (-120.365, 1.8, 1.883),
        (54.024, 1.7, None),
        (60.717, 3.97, 1.84666),  # 5
        (-6989.016, d6, None),
        (90.513, 1.5, 1.84666),
        (35.995, 6.13, 1.6968),
        (-117.445, 0.15, None),
        (58.981, 3.08, 1.7725),  # 10
        (115.128, 0.15, None),
        (49.513, 4.48, 1.6968),
        (1229.061, d13, None),
        (-110.357, 3.37, 1.78472),
        (-34.261, 1.3, 1.65844),  # 15
        (60.882, 2.87, None),
        (0.0, d17, None),
        (-129.95, 1.3, 1.84666),
        (42.128, 2.33, None),
        (-123.711, 2.27, 1.6968),  # 20
        (-52.154, 0.15, None),
        (62.882, 4.63, 1.7725),
        (-62.882, d23, None),  # 23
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
