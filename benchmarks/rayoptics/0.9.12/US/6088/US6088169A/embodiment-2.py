"""Zoom lens, 5 elements, 2.9 to 6.5 mm, f/2.9 to 6.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.15  # no value depends on it

POSITIONS = {  # d2, d4, d6, d11
    1: (10.272, 1.05, 1.275, 0.463),
    2: (6.1915, 4.2464, 2.1591, 0.463),
    3: (4.5862, 4.1207, 3.8901, 0.463),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.713296, 0.0083804, -0.0029339, 0.0010524, -0.00011307),
    4: (-12.74406, 0.00016003, 3.4612e-05, 7.8185e-07, -4.247e-08),
    6: (-19.18479, 0.005276, -7.1586e-05, 2.4015e-05, -9.754e-07),
}  # fmt: skip


def rows(d2, d4, d6, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (7.5862, 1.1, 1.58364),  # 1
        (2.2049, d2, None),
        (5.4069, 2.25, 1.49023),
        (-10.3207, d4, None),
        (5.1943, 1.65, 1.49023),  # 5
        (10.3105, d6, None),
        (-24.6432, 1.0, 1.84667),
        (2.9933, 3.0, 1.713),
        (-5.601, 2.0, None),
        (0.0, 0.55, 1.51633),  # 10
        (0.0, d11, None),  # 11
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
