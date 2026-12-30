"""Zoom lens, 6 elements, 24.7 to 48.5 mm, f/5.6 to 7.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (6.82, 7.060113),
    2: (3.25, 17.197331),
    3: (0.77, 31.024566),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.477818, -3.3103e-05, 9.3071e-06, -9.1547e-07, 3.9229e-08, -4.8666e-10),
    4: (0.508748, 0.000125269, -6.3097e-07, 5.2818e-07, -4.2155e-08, 1.1679e-09),
    8: (1.3154, 3.3773e-05, 9.4927e-07, -2.3984e-08, 5.5171e-10, -3.7568e-12),
    9: (0.500299, -8.1085e-05, 6.3584e-07, -4.657e-08, 7.5274e-10, -6.5558e-12),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-20.5, 0.9, 1.72825),  # 1
        (11.881, 0.15, None),
        (10.542, 3.0, 1.68893),
        (-18.905, 3.3, None),
        (-109.929, 1.0, 1.84666),  # 5
        (16.542, 3.6, 1.72342),
        (-12.047, d7, None),
        (-41.45, 3.1, 1.5247),
        (-19.684, 4.15, None),
        (-8.659, 1.3, 1.7725),  # 10
        (-55.009, d11, None),  # 11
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
