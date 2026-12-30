"""Zoom lens, 9 elements, 29 to 87.01 mm, f/3.6 to 9.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (2.68, 10.83, 8.437479),
    2: (9.32, 5.1, 26.500537),
    3: (17.67, 1.5, 55.4839),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 5.3732e-05, -5.1631e-08, 1.3376e-09),
    14: (0.0, 5.7141e-05, 6.8411e-08, 2.1756e-09),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-62.085, 1.5, 1.84666),  # 1
        (-197.883, 0.1, None),
        (150.182, 2.36, 1.7725),
        (-65.438, d4, None),
        (-19.051, 1.35, 1.83481),  # 5
        (13.187, 3.26, 1.80518),
        (-85.771, 1.08, None),
        (22.433, 4.27, 1.48749),
        (-10.602, 1.5, 1.84666),
        (-42.096, 1.68, None),  # 10
        (60.817, 2.87, 1.73077),
        (-16.711, 0.75, None),
        (0.0, d13, None),
        (-110.636, 2.82, 1.58547),
        (-30.467, 4.3, None),  # 15
        (-11.324, 1.4, 1.7725),
        (-1043.725, d17, None),  # 17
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
