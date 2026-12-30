"""Zoom lens, 5 elements, 36.3 to 70.2 mm, f/4.1 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (11.2443, 10.108903),
    2: (2.6998, 44.974869),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.00014457, -7.1581e-07, -2.0078e-08, 3.4199e-10, -3.4421e-12),
    3: (0.0, 5.9045e-05, -1.8217e-07, 1.5978e-08, -4.798e-10, 3.8659e-12),
    8: (0.0, 7.0915e-05, -5.6919e-07, 4.1662e-08, -7.3427e-10, 5.0883e-12),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (29.5317, 2.46, 1.7847),  # 1
        (15.7988, 2.72, None),
        (16.4352, 1.88, 1.6727),
        (16.229, 0.95, None),
        (59.8158, 3.13, 1.58913),  # 5
        (-12.0428, 1.0, None),
        (0.0, d7, None),
        (-31.2352, 3.29, 1.58423),
        (-20.1611, 4.3, None),
        (-10.4354, 1.88, 1.83481),  # 10
        (-30.6227, d11, None),  # 11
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
