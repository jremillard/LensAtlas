"""Zoom lens, 12 elements, 5.94 to 56.6 mm, f/2.8 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d12, d15, d20, d22
    1: (0.8, 22.1, 13.25, 0.8, 6.63),
    2: (12.78, 10.12, 9.51, 4.54, 6.63),
    3: (21.0, 1.9, 12.63, 1.43, 6.63),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-1.0, -2.1889e-05, 1.5575e-06, -3.2228e-08),
    16: (-1.0, -5.5786e-05, 1.1336e-07, -5.0252e-09),
}  # fmt: skip


def rows(d5, d12, d15, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (48.615, 1.4, 1.84666),  # 1
        (27.26, 5.68, 1.48749),
        (-157.966, 0.1, None),
        (24.989, 3.87, 1.72916),
        (85.363, d5, None),  # 5
        (34.274, 0.9, 1.883),
        (7.331, 2.83, None),
        (-12.862, 3.36, 1.84666),
        (-5.753, 0.9, 1.883),
        (62.11, 0.3, None),  # 10
        (24.942, 1.82, 1.64769),
        (-48.037, d12, None),
        (12.987, 2.32, 1.43426),
        (-14.055, 0.9, 1.61293),
        (-46.035, d15, None),  # 15
        (16.899, 2.17, 1.58913),
        (-36.362, 5.23, None),
        (13.818, 0.9, 1.84666),
        (6.479, 2.33, 1.51742),
        (21.067, d20, None),  # 20
        (0.0, 1.7, 1.51633),
        (0.0, d22, None),  # 22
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
