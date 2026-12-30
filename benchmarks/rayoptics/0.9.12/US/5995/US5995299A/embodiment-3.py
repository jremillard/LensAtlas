"""Zoom lens, 7 elements, 36.61 to 68.39 mm, f/6 to 11.2. RayOptics 0.9.12.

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
    1: (4.2469, 9.1236),
    2: (1.701, 29.04),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.12710643, -7.032027462e-05, -7.572450456e-07, -3.300966383e-08, 0.0),
    4: (-0.44487158, 0.0006288996, 1.154155508e-05, 4.808026727e-07, -3.713177367179e-08),
    11: (2.15033103, -0.0002729760726, 3.538484186e-06, -4.337401491e-07, 7.246317682542e-09),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (5.712, 2.0, 1.50459),  # 1
        (38.416, 0.34, None),
        (-30.147, 1.91, 1.883),
        (5.101, 0.04, None),
        (5.168, 2.0, 1.497),  # 5
        (-19.739, 1.05, None),
        (-78.557, 1.57, 1.67741),
        (-10.483, 0.73, None),
        (0.0, d9, None),
        (-29.24, 1.85, 1.67741),  # 10
        (-11.661, 1.54, None),
        (-7.247, 1.1, 1.883),
        (-19.243, 2.25, None),
        (-7.083, 1.5, 1.883),
        (-13.195, d15, None),  # 15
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
