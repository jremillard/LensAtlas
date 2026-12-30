"""Zoom lens, 10 elements, 15.5 to 52.92 mm, f/3.6 to 6.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.77  # no value depends on it

POSITIONS = {  # d6, d8, d14, d17, d19
    1: (45.37, 0.5, 0.5, 18.14, 11.66),
    2: (14.17, 0.99, 1.79, 6.96, 27.52),
    3: (0.66, 2.09, 1.65, 3.65, 49.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    18: (0.0, -5.6762e-05, -5.1722e-07, 6.2887e-09, -1.0299e-10, 4.7961e-13),
}  # fmt: skip


def rows(d6, d8, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (36.988, 2.0, 1.83481),  # 1
        (17.193, 9.24, None),
        (-131.121, 1.1, 1.834),
        (32.736, 2.45, None),
        (30.207, 3.81, 1.84666),  # 5
        (157.442, d6, None),
        (24.325, 4.0, 1.72916),
        (-116.396, d8, None),
        (0.0, 1.0, None),
        (27.299, 1.3, 1.6516),  # 10
        (48.916, 0.12, None),
        (17.981, 2.42, 1.60311),
        (-30.799, 0.8, 1.84666),
        (48.512, d14, None),
        (43.669, 0.7, 1.834),  # 15
        (9.035, 1.54, 1.84666),
        (13.879, d17, None),
        (382.548, 3.37, 1.48749),
        (-61.409, d19, None),  # 19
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
