"""Zoom lens, 10 elements, 36.05 to 68 mm, f/2.8 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (3.37, 9.69, 8.490107),
    2: (5.23, 5.09, 19.753219),
    3: (7.13, 1.71, 33.746012),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 1.5943e-05, 1.5268e-08, 4.2536e-11),
}  # fmt: skip


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-37.027, 1.5, 1.84666),  # 1
        (-97.101, 0.1, None),
        (43.933, 4.4, 1.7725),
        (-53.358, d4, None),
        (-23.481, 1.2, 1.83481),  # 5
        (33.049, 4.53, 1.80518),
        (-144.624, 3.45, None),
        (29.362, 7.0, 1.48749),
        (-14.587, 1.5, 1.80518),
        (-22.137, 0.19, None),  # 10
        (94.096, 3.0, 1.6691),
        (-62.289, 1.0, None),
        (0.0, d13, None),
        (-49.102, 3.0, 1.80518),
        (-24.857, 1.88, None),  # 15
        (-33.569, 1.3, 1.834),
        (-171.053, 3.08, None),
        (-18.539, 1.4, 1.7725),
        (-542.096, d19, None),  # 19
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
