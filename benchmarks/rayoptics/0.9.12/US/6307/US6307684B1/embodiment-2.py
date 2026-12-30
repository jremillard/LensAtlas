"""Zoom lens, 8 elements, 27.308 to 72.364 mm, f/4.53 to 10.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d16
    1: (2.57, 7.7, 5.8),
    2: (5.99, 3.99, 17.21),
    3: (10.63, 1.1, 36.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.31, -0.000306687, 5.89194e-06, -7.10315e-07, 2.84264e-08),
    12: (0.524, 0.00019691, 2.24386e-06, -3.06457e-08, 3.63029e-10),
}  # fmt: skip


def rows(d4, d11, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (12.595, 2.63, 1.72),  # 1
        (36.942, 1.12, None),
        (43.047, 1.0, 1.84666),
        (16.988, d4, None),
        (0.0, 0.64, None),  # 5
        (-10.489, 1.49, 1.755),
        (-30.286, 0.21, None),
        (19.885, 2.41, 1.48749),
        (-19.797, 0.37, None),
        (-83.248, 2.9, 1.56384),  # 10
        (-11.055, d11, None),
        (-13.377, 0.15, 1.52288),
        (-16.62, 2.55, 1.71736),
        (-12.597, 1.6, None),
        (-9.672, 1.3, 1.72916),  # 15
        (-165.291, d16, None),  # 16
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
