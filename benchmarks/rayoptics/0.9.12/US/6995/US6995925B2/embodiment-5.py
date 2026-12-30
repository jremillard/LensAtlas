"""Zoom lens, 6 elements, 5.1 to 14.2 mm, f/3.5 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 5
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d12
    1: (23.1, 7.05),
    2: (2.86, 16.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.3285, 6.666e-05, -6.76e-07, 2.231e-09, 1.543e-12),
    2: (-1.4108, 0.001131, 1.185e-06, 1.4e-10, 8.257e-15),
    6: (0.2904, -0.0002589, -6.511e-07, -2.562e-08, 2.008e-10),
    7: (-4.1702, 0.000489, 3.293e-06, 2.462e-08, 3.257e-10),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-356.532, 1.27, 1.51063),  # 1
        (4.47, 4.4, None),
        (9.123, 2.64, 1.74707),
        (12.68, d4, None),
        (0.0, 1.27, None),  # 5
        (6.936, 2.96, 1.51063),
        (-20.879, 1.59, None),
        (-124.274, 1.06, 1.83932),
        (5.744, 3.08, 1.48914),
        (-8.34, 1.54, None),  # 10
        (-18.179, 1.06, 1.49227),
        (-27.154, d12, None),
        (0.0, 1.3, 1.51872),
        (0.0, 2.19, None),  # 14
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
print(json.dumps(out))
