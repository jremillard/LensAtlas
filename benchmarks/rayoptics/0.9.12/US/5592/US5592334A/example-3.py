"""Zoom lens, 12 elements, 36.2 to 101.3 mm, f/4.7 to 6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d17, d23
    1: (5.2, 14.96, 7.075),
    2: (13.556, 7.086, 24.681),
    3: (21.22, 1.2, 50.868),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 8.2474e-05, 2.9562e-07, 4.6595e-10, 1.9196e-11),
}  # fmt: skip


def rows(d5, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.58, 1.834),  # 1
        (23.49, 4.5, 1.53172),
        (-319.998, 0.2, None),
        (25.975, 4.4, 1.51112),
        (-109.465, d5, None),  # 5
        (0.0, 1.2, None),
        (-20.917, 1.1, 1.72916),
        (46.812, 0.86, None),
        (-36.341, 1.04, 1.72916),
        (67.592, 0.23, None),  # 10
        (28.827, 3.0, 1.78472),
        (-24.287, 1.65, None),
        (40.494, 3.2, 1.56384),
        (-22.226, 0.83, None),
        (-16.009, 1.2, 1.80518),  # 15
        (30.462, 5.88, 1.6968),
        (-14.544, d17, None),
        (-57.572, 3.38, 1.78472),
        (-23.528, 0.4, None),
        (-34.802, 1.6, 1.7725),  # 20
        (-711.317, 4.8, None),
        (-18.184, 2.0, 1.7725),
        (-127.282, d23, None),  # 23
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
