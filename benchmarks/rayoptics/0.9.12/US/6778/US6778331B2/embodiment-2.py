"""Zoom lens, 12 elements, 77.25 to 289.96 mm, f/4.6 to 6.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d21
    1: (2.0, 30.45, 57.761527),
    2: (41.3, 11.41, 72.260109),
    3: (47.65, 2.5, 86.542719),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (0.0, 6.5887e-06, 1.1114e-09, 7.8836e-12),
}  # fmt: skip


def rows(d6, d11, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (76.414, 5.93, 1.48749),  # 1
        (1192.266, 0.1, None),
        (87.97, 1.6, 1.80518),
        (55.4, 1.22, None),
        (68.652, 6.09, 1.51633),  # 5
        (3673.768, d6, None),
        (-615.957, 1.2, 1.734),
        (19.297, 4.73, 1.80518),
        (55.66, 2.82, None),
        (-52.89, 1.0, 1.8061),  # 10
        (212.377, d11, None),
        (37.843, 4.8, 1.51633),
        (-104.394, 0.1, None),
        (25.137, 5.46, 1.48749),
        (-283.029, 1.1, 1.80518),  # 15
        (43.698, 0.2, 1.527),
        (49.826, 23.5, None),
        (44.43, 3.36, 1.64769),
        (-50.253, 4.95, None),
        (-24.878, 1.1, 1.804),  # 20
        (222.285, d21, None),  # 21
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
