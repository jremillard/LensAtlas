"""Zoom lens, 7 elements, 4.5269 to 12.88328 mm, f/2.5234 to 4.5401. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (14.72422, 2.0, 1.2),
    2: (5.33805, 8.5431, 0.6),
    3: (1.5, 13.63534, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00032314, 8.4338e-06, -2.1412e-07),
    6: (0.0, -0.001299, -7.1492e-06, -5.0874e-06),
    13: (0.0, -0.00050625, 1.8104e-05, -8.0922e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (1364.8623, 0.7, 1.7725),  # 1
        (7.7562, 2.7, None),
        (9.1332, 1.6, 1.84666),
        (12.6368, d4, None),
        (0.0, 1.2, None),  # 5
        (4.5764, 1.7, 1.8061),
        (-12.3191, 0.6, 1.84666),
        (-29.2855, 0.2, None),
        (10.1774, 0.6, 1.84666),
        (3.2791, d10, None),  # 10
        (-22.445, 1.5, 1.48749),
        (-8.107, d12, None),
        (12.7877, 1.5, 1.58913),
        (-100.0, 0.5, None),
        (0.0, 1.6, 1.54771),  # 15
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.1975, None),  # 18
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
