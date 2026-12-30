"""Zoom lens, 8 elements, 4.41 to 13.34 mm, f/2.8 to 4.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # object distance, d6, d15, d17
    1: (1e10, 16.33165, 6.24388, 0.43365),
    2: (1e10, 5.27225, 1.44528, 10.54547),
    3: (1e10, 2.40113, 2.657, 17.284),
    4: (100.0, 16.33165, 5.8025, 0.87502),
    5: (100.0, 5.27225, 0.5895, 11.40125),
    6: (100.0, 2.40113, 0.90003, 19.04098),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.0010697, 5.2702e-06, 2.0826e-06),
    15: (0.0, -3.9381e-06, 1.4383e-06, -1.8644e-06),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (11.2304, 2.2545, 1.7725),  # 1
        (4.2365, 3.6607, None),
        (40.7014, 0.6681, 1.58313),
        (6.2588, 1.8543, None),
        (9.1628, 1.2803, 1.84666),  # 5
        (15.0798, d6, None),
        (0.0, 0.0, None),
        (38.1499, 0.8998, 1.6516),
        (-13.1152, 0.4846, None),
        (6.2796, 1.5325, 1.741),  # 10
        (26.1871, 0.8772, None),
        (-25.9894, 3.0191, 1.7847),
        (5.219, 1.3095, None),
        (-13.0487, 1.2076, 1.6935),
        (-6.7316, d15, None),  # 15
        (8.55, 1.2992, 1.51633),
        (22.6042, d17, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.36, 1.54771),
        (0.0, 0.8, None),  # 20
        (0.0, 0.75, 1.51633),
        (0.0, 1.2, None),  # 22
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_6"] = focus(lens)
print(json.dumps(out))
