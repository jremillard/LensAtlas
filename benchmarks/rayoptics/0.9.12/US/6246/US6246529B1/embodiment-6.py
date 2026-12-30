"""Zoom lens, 10 elements, 20.6 to 34 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d9, d19
    1: (16.026, 8.519, 37.0),
    2: (2.243, 1.4, 53.3),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.74, 5.285e-06, 8.655e-09, 6.283e-12),
    19: (0.0, 6.784e-06, 1.28e-08, -5.151e-11),
}  # fmt: skip


def rows(d6, d9, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (73.206, 1.5, 1.7725),  # 1
        (16.443, 7.887, None),
        (85.215, 1.5, 1.804),
        (27.101, 6.662, None),
        (32.995, 4.789, 1.84666),  # 5
        (74.7, d6, None),
        (58.537, 4.475, 1.51742),
        (-24.656, 1.5, 1.804),
        (-72.058, d9, None),
        (0.0, 1.8, None),  # 10
        (-364.978, 2.647, 1.60729),
        (-32.717, 0.1, None),
        (26.39, 4.928, 1.48749),
        (-26.39, 1.5, 1.834),
        (-560.543, 9.647, None),  # 15
        (41.983, 1.5, 1.84666),
        (21.986, 3.089, None),
        (-89.046, 3.3, 1.58913),
        (-23.799, d19, None),  # 19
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
print(json.dumps(out))
