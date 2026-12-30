"""Zoom lens, 9 elements, 39 to 102 mm, f/4.26 to 8.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d16
    1: (4.221, 14.9943, 8.997035),
    2: (16.1911, 7.0434, 27.312164),
    3: (25.9893, 1.3371, 55.114161),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.9242e-06, -8.7733e-08, 1.4937e-10, -1.7e-11),
    11: (0.0, 2.9727e-05, -1.0938e-07, 2.7302e-09, -3.1071e-11),
    15: (-0.3437, 1.406e-05, -1.853e-08, -6.1387e-11, -3.813e-13),
}  # fmt: skip


def rows(d4, d11, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (98.2298, 1.5, 1.80518),  # 1
        (53.2737, 0.15, None),
        (36.746, 3.0, 1.6968),
        (170.0233, d4, None),
        (-20.8175, 2.0, 1.84666),  # 5
        (-11.9217, 1.324, 1.8044),
        (-69.0696, 0.7, None),
        (0.0, 3.207, None),
        (23.468, 3.0, 1.80518),
        (12.6265, 5.65, 1.617),  # 10
        (-22.0127, d11, None),
        (-41.8686, 1.5, 1.60311),
        (-71.903, 3.5, 1.5927),
        (-19.9669, 3.983, None),
        (-14.4128, 1.5, 1.72916),  # 15
        (541.6962, d16, None),  # 16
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
