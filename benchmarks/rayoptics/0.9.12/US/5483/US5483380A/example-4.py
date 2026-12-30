"""Zoom lens, 9 elements, 34.994 to 79.92 mm, f/3.6 to 8.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (11.886, 6.07785),
    2: (5.946, 24.652841),
    3: (2.697, 47.855851),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 1.8719e-05, 1.4994e-07, -6.9203e-09),
}  # fmt: skip


def rows(d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-26.612, 1.3, 1.6583),  # 1
        (-84.007, 1.8, None),
        (17.236, 2.34, 1.66892),
        (47.927, 1.2, None),
        (-43.062, 1.2, 1.801),  # 5
        (38.181, 0.7, None),
        (51.336, 2.16, 1.5725),
        (-39.936, 2.4, None),
        (31.441, 4.38, 1.61765),
        (-8.94, 1.2, 1.79952),  # 10
        (-18.73, 0.8, None),
        (0.0, d12, None),
        (-20.146, 2.04, 1.66998),
        (-13.667, 2.82, None),
        (-13.74, 1.2, 1.63854),  # 15
        (-52.693, 3.61, None),
        (-12.882, 1.8, 1.6968),
        (-26.219, d18, None),  # 18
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
