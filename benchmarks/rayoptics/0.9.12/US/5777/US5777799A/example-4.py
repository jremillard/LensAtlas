"""Zoom lens, 10 elements, 39 to 195 mm, f/3.7 to 12.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d18
    1: (4.0, 17.97, 9.848975),
    2: (14.54, 7.59, 40.846936),
    3: (22.38, 1.0, 103.851053),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 3.7238e-07, -2.4579e-09, 4.325e-09, 3.4388e-10),
    10: (-3.6504, -4.1257e-05, 2.5468e-06, -9.4561e-08, -1.0409e-10),
    11: (-0.1619, 1.3645e-05, 3.5216e-06, -1.3813e-07, 9.4317e-10),
    15: (0.6328, 2.5792e-05, -1.4904e-07, -8.2126e-11, 0.0),
    17: (-0.8135, -3.7173e-05, 3.9274e-07, -6.4019e-10, 0.0),
}  # fmt: skip


def rows(d5, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-34.582, 1.2, 1.834),  # 1
        (22.806, 4.05, 1.54814),
        (-34.307, 0.2, None),
        (28.254, 4.05, 1.51742),
        (-36.587, d5, None),  # 5
        (0.0, 1.5, None),
        (-17.477, 1.2, 1.7725),
        (15.261, 4.15, 1.72825),
        (-31.063, 0.2, None),
        (76.964, 4.16, 1.56384),  # 10
        (-26.479, 0.8, None),
        (-20.613, 1.2, 1.80518),
        (34.024, 3.98, 1.6968),
        (-14.224, d14, None),
        (-56.86, 3.85, 1.80518),  # 15
        (-23.307, 2.95, None),
        (-12.861, 1.85, 1.72916),
        (71.092, d18, None),  # 18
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
