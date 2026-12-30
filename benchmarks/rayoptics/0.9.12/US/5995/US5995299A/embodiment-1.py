"""Zoom lens, 6 elements, 36.3 to 68.2 mm, f/5.6 to 10.52. RayOptics 0.9.12.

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
    1: (6.6254, 7.5239),
    2: (1.42, 28.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (83.34670923, -0.0001816053565, 7.584823996e-06, -6.314177143e-07, 4.289681475e-08),
    12: (0.1069475, 0.0001342305619, -5.05139552e-06, 4.306722647e-08, -2.645042034e-11),
    13: (-0.58170711, 0.0001338778702, 5.92095959e-07, -5.496570198e-08, 5.394800516e-10),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (5.887, 2.0, 1.497),  # 1
        (34.081, 1.04, None),
        (-54.884, 1.3013, 1.883),
        (5.187, 0.03, None),
        (5.223, 1.84, 1.48749),  # 5
        (-194.43, 0.18, None),
        (-23.783, 1.37, 1.75211),
        (-9.31, 0.95, None),
        (0.0, 0.9, None),
        (0.0, d10, None),  # 10
        (-11.517, 2.25, 1.59551),
        (-8.73, 4.4, None),
        (-6.755, 0.9, 1.72916),
        (-31.878, d14, None),  # 14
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
