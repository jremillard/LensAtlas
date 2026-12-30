"""Zoom lens, 12 elements, 28.9 to 77.79 mm, f/4 to 8.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d22
    1: (3.1, 9.24, 8.25),
    2: (8.44, 4.67, 25.44),
    3: (11.86, 2.28, 47.38),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -3.0610322e-05, 1.730828e-08, 1.781947e-09),
    16: (0.0, 4.0322927e-05, 1.458405e-07, 7.6957961e-10),
}  # fmt: skip


def rows(d6, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-67.0, 1.5, 1.834),  # 1
        (32.841, 1.57, None),
        (33.282, 5.7, 1.6968),
        (-47.946, 0.1, None),
        (103.144, 2.24, 1.6968),  # 5
        (-373.767, d6, None),
        (-24.342, 1.2, 1.83481),
        (10.901, 3.81, 1.80518),
        (186.186, 1.14, None),
        (-40.665, 1.4, 1.49176),  # 10
        (-30.995, 0.35, None),
        (16.021, 6.7, 1.48749),
        (-10.437, 1.48, 1.80518),
        (-40.945, 0.72, None),
        (233.92, 2.4, 1.73077),  # 15
        (-16.992, d16, None),
        (-56.187, 3.1, 1.80518),
        (-20.665, 1.46, None),
        (-35.093, 1.3, 1.834),
        (140.537, 4.35, None),  # 20
        (-10.761, 1.4, 1.7725),
        (-47.917, d22, None),  # 22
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
