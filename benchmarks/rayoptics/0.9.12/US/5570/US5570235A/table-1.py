"""Zoom lens, 7 elements, 36.26 to 77.12 mm, f/4.3 to 9.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (8.91, 10.96),
    2: (5.79, 22.35),
    3: (2.89, 44.83),
}

ASPHERES = {  # surface: K, A4, A6
    10: (0.0, 0.00011264, 1.5322e-06),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (16.39, 2.1, 1.58144),  # 1
        (34.28, 1.49, None),
        (-11.634, 1.21, 1.84666),
        (-24.9, 0.31, None),
        (-75.994, 4.14, 1.51823),  # 5
        (-11.652, 0.1, None),
        (72.105, 2.91, 1.56732),
        (-8.6, 1.4, 1.83481),
        (-18.483, d9, None),
        (-42.308, 2.37, 1.58547),  # 10
        (-21.95, 3.67, None),
        (-8.483, 1.4, 1.804),
        (-33.75, d13, None),  # 13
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
