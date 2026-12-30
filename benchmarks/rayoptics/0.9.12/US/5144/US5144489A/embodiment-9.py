"""Zoom lens, 11 elements, 30.807 to 78.51 mm, f/4.1 to 10.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d19
    1: (12.1718, 4.015684),
    2: (5.4609, 22.06731),
    3: (1.5524, 48.859884),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -8.055e-06, 1.774e-07, -2.356e-09, 3.921e-12),
}  # fmt: skip


def rows(d12, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (21.771, 3.0, 1.53172),  # 1
        (80.103, 1.9, None),
        (-24.939, 1.6, 1.79668),
        (94.807, 2.0, None),
        (-70.034, 1.1, 1.78797),  # 5
        (10.42, 4.1, 1.65844),
        (-29.415, 0.2, None),
        (20.544, 4.0, 1.51454),
        (-10.402, 1.1, 1.79504),
        (-15.873, 2.73, None),  # 10
        (0.0, 1.2, 1.6727),
        (-92.833, d12, None),
        (-22.852, 3.3, 1.79668),
        (-13.392, 2.5, None),
        (-11.286, 1.5, 1.84042),  # 15
        (-24.8, 0.03, 1.49712),
        (-29.117, 2.6, None),
        (-17.0, 1.3, 1.64),
        (-75.985, d19, None),  # 19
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
