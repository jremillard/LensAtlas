"""Zoom lens, 9 elements, 39 to 135 mm, f/4.8 to 12.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (2.41, 13.38, 9.99),
    2: (9.68, 7.07, 29.37),
    3: (16.35, 2.3, 67.21),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 8.6288e-06, -2.5464e-07, 0.0),
    14: (0.0, 7.7628e-05, -4.6815e-07, 9.9224e-09),
    15: (0.0, -1.9268e-05, -3.1624e-07, -2.5345e-09),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-25.16, 1.5, 1.84666),  # 1
        (-34.0, 0.1, None),
        (42.69, 3.4, 1.48749),
        (-42.69, d4, None),
        (-19.5, 1.5, 1.883),  # 5
        (69.97, 0.35, None),
        (24.582, 1.5, 1.834),
        (9.0, 3.84, 1.69895),
        (-43.469, 1.79, None),
        (35.5, 2.0, 1.84666),  # 10
        (14.548, 3.5, 1.66625),
        (-22.071, 1.0, None),
        (0.0, d13, None),
        (-49.365, 2.72, 1.58547),
        (-22.95, 3.45, None),  # 15
        (-9.68, 1.5, 1.6968),
        (-132.397, d17, None),  # 17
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
