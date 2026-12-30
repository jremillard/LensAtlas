"""Zoom lens, 11 elements, 77.25 to 289.95 mm, f/4.6 to 6.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d20
    1: (2.0, 31.23, 56.479978),
    2: (41.28, 11.64, 71.870565),
    3: (47.95, 2.5, 85.823889),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -3.5622e-06, -1.1327e-09, -1.7079e-12),
}  # fmt: skip


def rows(d6, d11, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (95.365, 5.74, 1.48749),  # 1
        (-727.23, 0.1, None),
        (91.304, 1.6, 1.80518),
        (56.791, 0.55, None),
        (61.595, 6.21, 1.51633),  # 5
        (555.784, d6, None),
        (-612.98, 1.2, 1.741),
        (20.174, 4.58, 1.80518),
        (56.107, 2.87, None),
        (-53.265, 1.0, 1.83481),  # 10
        (386.479, d11, None),
        (31.592, 5.4, 1.58913),
        (-107.775, 0.1, None),
        (55.462, 4.62, 1.48749),
        (-55.462, 1.0, 1.80518),  # 15
        (144.073, 25.7, None),
        (43.218, 3.22, 1.64769),
        (-55.932, 4.75, None),
        (-25.877, 1.2, 1.804),
        (147.884, d20, None),  # 20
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
