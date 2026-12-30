"""Lens with several focus positions, 11 elements, 35.35 to 32.43 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d12, d21
    1: (1e10, 9.164, 10.964, 57.99746),
    2: (313.1243, 11.073, 9.056, 57.99663),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, 2.898e-06, -6.016e-10, -1.043e-11),
    21: (0.0, 4.805e-06, 7.12e-09, -1.293e-11),
}  # fmt: skip


def rows(d7, d12, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (62.717, 2.4, 1.72916),  # 1
        (24.747, 8.97, None),
        (59.955, 2.4, 1.72916),
        (24.755, 0.2, 1.53256),
        (20.868, 8.459, None),  # 5
        (166.499, 2.0, 1.7725),
        (109.654, d7, None),
        (91.029, 8.0, 1.80518),
        (2319.019, 2.569, None),
        (35.31, 11.0, 1.53996),  # 10
        (-29.513, 2.0, 1.801),
        (-44.821, d12, None),
        (110.52, 3.435, 1.497),
        (-57.66, 0.58, None),
        (-32.433, 1.5, 1.8061),  # 15
        (-194.75, 2.0, None),
        (0.0, 7.241, None),
        (78.614, 3.0, 1.80518),
        (39.776, 1.064, None),
        (102.375, 3.87, 1.58636),  # 20
        (-39.58, d21, None),  # 21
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
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
