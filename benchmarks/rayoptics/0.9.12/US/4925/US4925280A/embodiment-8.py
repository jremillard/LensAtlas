"""Zoom lens, 6 elements, 9 to 54 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.45  # no value depends on it

POSITIONS = {  # d3, d7, d8, d12
    1: (3.0, 36.707, 13.35, 27.15887),
    2: (23.279, 16.428, 10.657, 29.85191),
    3: (39.443, 0.264, 11.5, 29.00883),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 4.089e-05, 1.264e-06, -2.2334e-08),
    6: (0.0, 8.4542e-05, 1.1221e-06, -3.1179e-09),
    12: (0.0, 6.7994e-05, -3.142e-07, 1.4652e-08),
}  # fmt: skip


def rows(d3, d7, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (32.7173, 2.0, 1.80518),  # 1
        (20.8402, 8.2852, 1.60562),
        (408.8852, d3, None),
        (-38.959, 0.9992, 1.883),
        (11.8044, 4.0, None),  # 5
        (-32.6605, 2.498, 1.84666),
        (-17.3734, d7, None),
        (0.0, d8, None),
        (25.3584, 1.0008, 1.84666),
        (13.5803, 0.5684, None),  # 10
        (12.3385, 7.2817, 1.60311),
        (-22.1828, d12, None),  # 12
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
