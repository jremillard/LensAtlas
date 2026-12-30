"""Zoom lens, 11 elements, 36.2 to 77.2 mm, f/2.9 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d17, d21
    1: (3.5, 17.509, 8.312636),
    2: (14.032, 9.651, 20.05505),
    3: (18.789, 2.5, 40.402996),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 4.2078e-05, 4.7849e-08, 2.0427e-09, -1.8664e-11),
}  # fmt: skip


def rows(d5, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.5, 1.78472),  # 1
        (67.225, 4.1, 1.61405),
        (237.641, 0.2, None),
        (34.228, 4.8, 1.6968),
        (407.736, d5, None),  # 5
        (-47.492, 1.1, 1.72916),
        (16.774, 1.601, None),
        (24.127, 3.5, 1.80518),
        (-95.068, 2.0, None),
        (0.0, 2.0, None),  # 10
        (-149.985, 3.5, 1.58913),
        (-28.924, 1.2, None),
        (-24.694, 1.6, 1.78472),
        (34.573, 5.3, 1.61272),
        (-26.622, 0.2, None),  # 15
        (-76.103, 4.0, 1.6968),
        (-19.077, d17, None),
        (-33.416, 3.242, 1.78472),
        (-24.56, 3.839, None),
        (-25.011, 2.1, 1.72916),  # 20
        (96.031, d21, None),  # 21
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
