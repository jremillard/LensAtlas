"""Zoom lens, 16 elements, 97 to 41 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d15, d33
    1: (58.457, 3.354, 6.0, 5.61746),
    2: (29.776, 33.511, 4.523, 5.617627),
    3: (1.2, 64.691, 1.919, 5.618031),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (0.0, 3.9481e-07, 1.3982e-10, 4.3892e-13),
}  # fmt: skip


def rows(d5, d11, d15, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (252.054, 4.0, 1.80518),  # 1
        (117.588, 8.8, 1.62041),
        (-1762.767, 0.3, None),
        (118.022, 5.0, 1.62041),
        (360.194, d5, None),  # 5
        (102.464, 2.5, 1.497),
        (27.114, 15.5, None),
        (-122.81, 2.0, 1.497),
        (56.749, 0.3, None),
        (39.855, 4.0, 1.7495),  # 10
        (76.034, d11, None),
        (-71.613, 1.5, 1.497),
        (45.146, 3.0, None),
        (45.905, 3.0, 1.7495),
        (67.478, d15, None),  # 15
        (114.769, 4.0, 1.4914),
        (-61.0, 0.3, None),
        (0.0, 0.0, None),
        (44.737, 6.0, 1.62041),
        (-60.414, 1.5, 1.70154),  # 20
        (95.241, 0.3, None),
        (33.018, 1.7, 1.5168),
        (27.52, 58.0, None),
        (616.333, 10.3, 1.497),
        (-39.35, 1.5, None),  # 25
        (-38.959, 2.8, 1.7495),
        (-92.977, 0.3, None),
        (2570.562, 6.0, 1.497),
        (-103.86, 0.3, None),
        (145.463, 5.5, 1.497),  # 30
        (-247.352, 5.0, None),
        (0.0, 105.5, 1.5168),
        (0.0, d33, None),  # 33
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
