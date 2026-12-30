"""Camera lens, 12 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d21
    1: (1e10, 15.87, 153.122414),
    2: (970.853618, 4.95, 164.049869),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, -7.869e-07, -5.331e-11, 1.765e-14),
}  # fmt: skip


def rows(d6, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (1039.279, 12.51, 1.72916),  # 1
        (7744.716, 0.41, None),
        (272.341, 7.13, 1.834),
        (92.782, 29.31, None),
        (731.794, 12.84, 1.7618),  # 5
        (-596.986, d6, None),
        (312.76, 5.3, 1.72916),
        (83.319, 37.82, None),
        (128.385, 36.69, 1.80518),
        (-459.874, 10.6, None),  # 10
        (-528.398, 6.52, 1.74),
        (64.793, 35.67, 1.8044),
        (-126.675, 11.8, None),
        (-114.137, 1.22, 1.5201),
        (-88.794, 7.34, 1.78472),  # 15
        (223.786, 10.72, None),
        (-288.491, 6.11, 1.80518),
        (-1508.807, 20.48, 1.7725),
        (-108.715, 0.41, None),
        (-299.707, 19.22, 1.618),  # 20
        (-95.521, d21, None),  # 21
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
