"""Zoom lens, 10 elements, 25.1 to 99.9 mm, f/4.5 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d16, d20
    1: (1.0, 27.595, 5.469, 33.66),
    2: (13.75, 12.388, 2.906, 46.66),
    3: (26.349, 2.132, 1.0, 63.73),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 2.9181e-05, 1.3889e-07, 3.1922e-10, 1.5436e-12),
    19: (0.0, -7.7482e-05, -3.2732e-07, 2.5377e-09, -2.143e-11),
}  # fmt: skip


def rows(d3, d9, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (57.809, 2.0, 1.84666),  # 1
        (37.754, 5.9, 1.72916),
        (772.201, d3, None),
        (0.0, 1.2, 1.7725),
        (20.886, 6.6, None),  # 5
        (-62.168, 1.2, 1.7725),
        (28.92, 0.2, None),
        (26.984, 2.9, 1.84666),
        (-3780.748, d9, None),
        (0.0, 1.0, None),  # 10
        (35.133, 2.2, 1.51633),
        (-148.923, 0.2, None),
        (18.464, 2.4, 1.48749),
        (125.952, 1.6, None),
        (-20.686, 1.2, 1.84666),  # 15
        (-61.416, d16, None),
        (25.457, 3.1, 1.65844),
        (-54.972, 5.4, None),
        (127.57, 1.2, 1.7725),
        (25.264, d20, None),  # 20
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
