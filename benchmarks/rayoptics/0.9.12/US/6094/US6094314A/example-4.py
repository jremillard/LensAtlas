"""Zoom lens, 2 elements, 5 to 9 mm, f/2.8 to 2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.25  # no value depends on it

POSITIONS = {  # d2, d8
    1: (28.4191, 9.19),
    2: (14.5295, 10.1),
    3: (6.813, 11.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1633465, 9.26461e-06, -3.832943e-07, -1.235999e-08, 8.779947e-11),
    4: (0.3237935, -0.001424585, -1.798425e-05, -2.372833e-07, -3.022523e-07),
    6: (-3.381935, 2.563489e-08, -4.567303e-09, 3.878218e-10, 0.0),
}  # fmt: skip


def rows(d2, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (92.644382, 2.0, 1.49241),  # 1
        (10.17473, d2, None),
        (0.0, 2.703972, None),
        (-24.280255, 6.063824, 1.670029),
        (-6.393905, 3.791122, None),  # 5
        (89569.502666, 0.0, 1001.0),
        (0.0, 1.5, 1.49241),
        (0.0, d8, None),  # 8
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
