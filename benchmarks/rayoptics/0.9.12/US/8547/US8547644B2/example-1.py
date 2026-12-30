"""Zoom lens, 10 elements, 18.2 to 43.58 mm, f/3.15 to 5.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.91  # no value depends on it

POSITIONS = {  # d4, d14, d18
    1: (13.81, 5.43, 3.38),
    2: (4.23, 6.19, 10.14),
    3: (1.07, 5.95, 17.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.95173e-06, 1.86983e-08, -2.57862e-11, 5.35818e-13),
    5: (0.0, -3.60233e-05, 6.33323e-08, -3.15737e-09, 2.19929e-11),
    11: (0.0, -8.49559e-05, -8.8834e-08, -1.25196e-08, 3.31415e-10),
    16: (0.0, -1.48553e-05, -7.01648e-07, 1.21614e-08, -1.83716e-10),
}  # fmt: skip


def rows(d4, d14, d18):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (-96.288, 1.8, 1.7725),  # 1
        (14.859, 4.34, None),
        (21.917, 2.46, 2.0196),
        (35.824, d4, None),
        (19.378, 3.63, 1.59201),  # 5
        (-37.041, 0.1, None),
        (23.428, 1.93, 1.55332),
        (-75.05, 0.8, 1.84666),
        (100.131, 2.19, None),
        (0.0, 2.0, None),  # 10
        (-29.976, 1.4, 1.73077),
        (14.572, 0.0, None),
        (14.572, 3.03, 1.55332),
        (-12.598, d14, None),
        (-26.629, 2.36, 1.80486),  # 15
        (-14.939, 3.46, None),
        (-9.182, 1.2, 1.804),
        (-106.903, d18, None),
        (-88.093, 3.2, 1.883),
        (-28.441, 0.1, None),  # 20
        (0.0, 2.36, 1.5168),
        (0.0, 1.1, None),
        (0.0, 0.5, 1.5168),
        (0.0, 0.5, None),  # 24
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
