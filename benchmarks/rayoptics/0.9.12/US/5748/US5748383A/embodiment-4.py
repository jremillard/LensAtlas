"""Zoom lens, 13 elements, 30.895 to 147.828 mm, f/4.25 to 11.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d13, d18, d24
    1: (0.6059, 6.9291, 3.5723, 18.4427, 7.67378),
    2: (10.4855, 4.5354, 2.8976, 10.137, 28.63707),
    3: (26.1501, 1.8177, 5.2106, 1.8177, 69.06404),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.7552, -3.58895e-05, -1.58119e-08, -2.36594e-09, 9.68023e-12),
}  # fmt: skip


def rows(d3, d10, d13, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (44.5313, 5.4529, 1.48749),  # 1
        (-48.9895, 1.3329, 1.84666),
        (-94.5796, d3, None),
        (25.0213, 0.9694, 1.6968),
        (11.816, 3.7959, None),  # 5
        (-50.3337, 1.3329, 1.835),
        (13.3518, 2.7871, 1.80518),
        (82.1339, 0.1212, None),
        (22.7845, 1.9388, 1.60342),
        (109.4243, d10, None),  # 10
        (-114.0073, 1.6965, 1.835),
        (-21.7264, 0.9694, None),
        (0.0, d13, None),
        (-13.539, 0.9694, 1.8061),
        (19.3508, 3.0294, 1.5168),  # 15
        (-15.8192, 0.1212, None),
        (44.1555, 2.9082, 1.60738),
        (-16.9571, d18, None),
        (-68.1265, 3.2718, 1.76182),
        (-21.937, 0.4028, None),  # 20
        (-77.4049, 1.2118, 1.835),
        (302.933, 5.156, None),
        (-14.583, 1.4541, 1.835),
        (-134.763, d24, None),  # 24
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
