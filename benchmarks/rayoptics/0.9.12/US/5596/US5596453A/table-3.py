"""Zoom lens, 9 elements, 28.993 to 81.847 mm, f/3.68 to 10.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (7.031, 8.05),
    2: (2.06, 53.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-14.2260442053, 9.457734331332e-05, 4.974152040778e-06, -5.781046970933e-08, 5.486767653756e-10),
    14: (-0.676377705, 3.996822694902e-05, 2.492726584456e-06, -1.881033826834e-09, -1.214108316474e-10),
}  # fmt: skip


def rows(d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (19.243, 2.3, 1.54072),  # 1
        (90.144, 0.95, None),
        (-28.817, 3.5, 1.834),
        (9.32, 0.5, None),
        (14.283, 3.71, 1.69895),  # 5
        (-36.931, 0.1, None),
        (29.512, 3.14, 1.497),
        (-7.44, 3.36, 1.834),
        (-13.946, 0.1, None),
        (-86.53, 1.92, 1.5168),  # 10
        (-12.051, 1.0, None),
        (0.0, d12, None),
        (-27.449, 3.11, 1.72342),
        (-14.671, 1.5, None),
        (-9.182, 1.75, 1.72),  # 15
        (-25.279, 2.91, None),
        (-9.527, 1.3, 1.713),
        (-24.072, d18, None),  # 18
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
