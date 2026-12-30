"""Zoom lens, 18 elements, 18.5 to 131 mm, f/3.6 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d14, d19, d23, d29, d31
    1: (2.1, 20.47, 2.71, 11.5, 1.71, 38.00472),
    2: (24.69, 8.74, 10.05, 4.16, 2.22, 54.099609),
    3: (49.82, 2.5, 13.21, 1.0, 2.43, 66.793636),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.1773e-05, -9.7337e-09, -7.9251e-11, 3.8347e-13),
    29: (0.0, 1.2318e-05, 3.1586e-08, -1.5661e-10, 6.4193e-13),
}  # fmt: skip


def rows(d5, d14, d19, d23, d29, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (209.6422, 2.0, 1.801),  # 1
        (51.5283, 8.3, 1.48749),
        (-462.8887, 0.1, None),
        (55.255, 5.5, 1.6968),
        (587.3002, d5, None),  # 5
        (96.3839, 0.15, 1.55389),
        (73.9739, 1.2, 1.7725),
        (13.6155, 6.5, None),
        (-36.2865, 1.0, 1.79952),
        (42.0067, 0.1, None),  # 10
        (28.5709, 4.8, 1.84666),
        (-32.0747, 0.8, None),
        (-21.8196, 1.0, 1.7859),
        (-167.077, d14, None),
        (68.3479, 2.7, 1.62041),  # 15
        (-31.0076, 0.1, None),
        (25.3437, 3.6, 1.48749),
        (-29.8606, 1.0, 1.84666),
        (-639.6293, d19, None),
        (-32.1617, 1.0, 1.7725),  # 20
        (25.2558, 0.07, None),
        (25.5354, 2.3, 1.80518),
        (149.6527, d23, None),
        (68.7863, 5.1, 1.49782),
        (-22.7752, 0.1, None),  # 25
        (72.2479, 4.6, 1.49782),
        (-27.9147, 1.0, 1.7725),
        (-36.0459, 0.05, 1.55389),
        (-34.3293, d29, None),
        (-29.1501, 1.2, 1.801),  # 30
        (-109.0652, d31, None),  # 31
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
