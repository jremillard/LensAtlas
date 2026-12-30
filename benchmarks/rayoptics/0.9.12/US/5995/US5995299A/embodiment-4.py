"""Zoom lens, 7 elements, 36.49 to 90 mm, f/5.2 to 12.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (5.3867, 8.4596),
    2: (1.5, 42.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.83362988, 0.0003353893001, 2.741861592e-06, -3.464217529e-08, 2.783582871e-09),
    3: (10.59619118, -1.605292773e-05, 5.825004555e-06, 1.294941008e-07, -1.864891919e-09),
    11: (-0.86621618, 0.0001689435763, -1.901157908e-06, -2.696571029e-08, 2.820752272e-10),
    12: (-1.03604757, 0.0002214599244, 3.340327583e-06, 2.659042632e-08, 4.467926866e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (6.953, 2.0, 1.48749),  # 1
        (-25.839, 0.1, None),
        (-20.073, 2.59, 1.883),
        (9.899, 0.43, None),
        (45.122, 1.7, 1.497),  # 5
        (-11.864, 0.51, None),
        (-25.356, 1.56, 1.67741),
        (-10.463, 0.95, None),
        (0.0, d9, None),
        (-10.875, 1.95, 1.67741),  # 10
        (-6.493, 1.18, None),
        (-6.427, 0.78, 1.883),
        (-13.044, 4.3, None),
        (-7.312, 0.8, 1.883),
        (-14.288, d15, None),  # 15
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
