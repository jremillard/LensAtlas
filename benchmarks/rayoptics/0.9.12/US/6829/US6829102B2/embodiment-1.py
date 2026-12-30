"""Zoom lens, 6 elements, 5.8 to 14.159 mm, f/2.81 to 4.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (14.12, 1.563, 4.712, 1.933207),
    2: (4.79, 9.12, 4.022, 1.932668),
    3: (1.7, 15.52, 3.09, 1.933039),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.83389, -2.39153e-05, 5.82936e-06, -2.27984e-07, 3.1235e-09),
    3: (0.14308, 6.13477e-06, 7.36155e-07, -4.44635e-08, 8.38997e-10),
    6: (-0.36782, -7.15076e-05, -1.86198e-06, 1.8104e-07, -6.28811e-09),
    11: (-0.41879, -9.75228e-05, 4.51237e-06, -1.51236e-07, 2.37344e-09),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (89.052, 1.54, 1.773),  # 1
        (5.488, 2.96, None),
        (13.481, 3.33, 1.847),
        (46.348, d4, None),
        (0.0, 1.0, None),  # 5
        (8.54, 4.0, 1.83369),
        (-19.184, 2.23, 1.78376),
        (7.311, 0.72, None),
        (24.627, 1.76, 1.62797),
        (-13.316, d10, None),  # 10
        (16.333, 1.93, 1.487),
        (-142.046, d12, None),
        (0.0, 3.25, 1.5168),
        (0.0, d14, None),  # 14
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
