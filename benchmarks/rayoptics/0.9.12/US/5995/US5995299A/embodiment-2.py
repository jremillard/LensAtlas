"""Zoom lens, 6 elements, 36.22 to 68.03 mm, f/4.5 to 8.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (7.1873, 8.4699),
    2: (1.44, 31.404),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (100.0, -0.0002498859204, 2.165785814186e-06, -4.357368236e-08, 2.446407999e-09),
    12: (0.99213252, 0.0001109560274, -2.590069698e-06, 1.589761287e-08, 4.394952094e-10),
    13: (-0.53318183, 0.0001153374011, 7.566266274e-07, -6.237312952e-08, 4.535111578e-10),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (6.504, 1.81, 1.497),  # 1
        (15.589, 1.43, None),
        (-88.504, 0.84, 1.8475),
        (6.284, 0.01, None),
        (6.284, 2.0, 1.48749),  # 5
        (-16.204, 0.89, None),
        (-12.539, 1.81, 1.75211),
        (-8.902, 1.2, None),
        (0.0, 0.9, None),
        (0.0, d10, None),  # 10
        (-26.267, 2.72, 1.57309),
        (-12.758, 3.62, None),
        (-7.731, 0.95, 1.755),
        (-62.194, d14, None),  # 14
    ]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg1"] = focal_length(build(table[0:8], first=1))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
