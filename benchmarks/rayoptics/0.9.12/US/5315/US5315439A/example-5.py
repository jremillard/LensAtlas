"""Zoom lens, 7 elements, 29 to 77.32 mm, f/3.5 to 8.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (3.3, 11.13, 8.3),
    2: (7.14, 5.34, 27.13),
    3: (10.0, 2.35, 50.91),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -3.3845769e-05, -2.9857214e-07, 9.7450605e-10),
    9: (0.0, 8.2760916e-05, 1.8424225e-07, 3.9884961e-10),
    10: (0.0, 4.4248919e-05, 3.7472218e-07, -9.7513187e-10),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-44.091, 1.5, 1.834),  # 1
        (-158.262, 2.11, None),
        (172.771, 4.12, 1.6968),
        (-36.48, d4, None),
        (-20.537, 5.26, 1.7859),  # 5
        (-928.676, 2.33, None),
        (17.816, 2.3, 1.80518),
        (13.815, 7.0, 1.58913),
        (-15.87, d9, None),
        (-52.722, 2.95, 1.68893),  # 10
        (-24.052, 3.18, None),
        (-11.747, 1.4, 1.7725),
        (329.855, d13, None),  # 13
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
