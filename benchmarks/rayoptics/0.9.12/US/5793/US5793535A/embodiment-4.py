"""Zoom lens, 10 elements, 39.3 to 155.02 mm, f/4.5 to 12.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d18
    1: (3.11, 18.21, 9.548401),
    2: (19.1, 5.57, 53.105373),
    3: (23.09, 2.3, 86.240539),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 4.5197e-05, -6.8199e-08, 2.0809e-09),
    15: (0.0, 3.2729e-05, -3.3728e-08, 1.2831e-09),
}  # fmt: skip


def rows(d5, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-23.81, 2.0, 1.734),  # 1
        (74.09, 3.88, 1.48749),
        (-20.097, 0.1, None),
        (33.281, 3.76, 1.48749),
        (-105.921, d5, None),  # 5
        (-15.966, 1.5, 1.83481),
        (20.339, 2.3, 1.84666),
        (117.876, 0.1, None),
        (22.771, 2.6, 1.84666),
        (14.683, 2.58, 1.56883),  # 10
        (-39.81, 0.1, None),
        (88.891, 2.65, 1.58913),
        (-18.242, 1.0, None),
        (0.0, d14, None),
        (-31.463, 4.0, 1.58547),  # 15
        (-20.701, 4.04, None),
        (-13.0, 2.0, 1.618),
        (189.593, d18, None),  # 18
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
