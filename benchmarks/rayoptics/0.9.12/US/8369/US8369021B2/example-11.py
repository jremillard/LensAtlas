"""Zoom lens, 8 elements, 10.25 to 29.3 mm, f/3.21 to 5.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d6, d15, d16, d18
    1: (20.44984, 1.64146, 9.83676, 5.000099),
    2: (8.24323, 3.10308, 15.68322, 5.000158),
    3: (0.97475, 5.59093, 25.63465, 5.000306),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4429, 1.095e-05, -1.6781e-08, 1.1859e-09, -2.1002e-11),
    15: (-156.719, 3.9178e-05, 5.3739e-06, -2.2606e-07, 9.6556e-09),
}  # fmt: skip


def rows(d6, d15, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (33.1037, 2.0, 1.864),  # 1
        (8.2285, 5.5949, None),
        (94.5412, 1.0, 1.67),
        (24.7165, 0.6593, None),
        (16.6381, 2.5, 1.84666),  # 5
        (43.9787, d6, None),
        (12.6258, 1.7554, 1.755),
        (98.1126, 0.99, None),
        (0.0, 0.99, None),
        (13.0084, 2.0, 1.497),  # 10
        (-30.8291, 1.0, 1.85026),
        (19.4682, 3.3586, None),
        (31.81, 1.1794, 1.497),
        (-33.4999, 1.6157, 1.902),
        (-55.0127, d15, None),  # 15
        (0.0, d16, None),
        (0.0, 3.07, 1.5168),
        (0.0, d18, None),  # 18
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
