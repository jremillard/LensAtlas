"""Zoom lens, 12 elements, 7.68 to 61.1 mm, f/2.76 to 2.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.38  # no value depends on it

POSITIONS = {  # d5, d7, d10, d16, d21
    1: (1.0, 6.5, 27.02591, 16.98186, 12.37145),
    2: (9.92095, 14.0, 10.60496, 11.4941, 17.58385),
    3: (22.90002, 8.60227, 3.02362, 14.13713, 15.1039),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.3249e-05, 2.7525e-08, -1.2317e-09, 3.2298e-12),
    18: (0.0, 2.9747e-05, -7.2779e-08, -7.6127e-11, 5.3172e-12),
}  # fmt: skip


def rows(d5, d7, d10, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (72.4877, 1.5, 1.860741),  # 1
        (37.9615, 8.0, 1.603001),
        (-235.8323, 0.5, None),
        (30.5625, 5.7452, 1.6968),
        (88.5963, d5, None),  # 5
        (-87.2898, 1.2, 1.58913),
        (8.9513, d7, None),
        (-24.2898, 1.5, 1.723421),
        (10.0575, 3.4086, 1.860741),
        (70.4631, d10, None),  # 10
        (0.0, 1.0, None),
        (16.806, 3.0, 1.5168),
        (-11.4954, 0.8, 1.744),
        (-14.4175, 1.2, None),
        (-13.1313, 2.0, 1.744),  # 15
        (-35.8019, d16, None),
        (20.6744, 5.9965, 1.5168),
        (-86.3505, 0.1042, None),
        (23.9343, 4.9944, 1.5168),
        (-17.3273, 2.5, 1.860741),  # 20
        (-92.2689, d21, None),  # 21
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
