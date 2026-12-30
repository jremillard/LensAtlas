"""Zoom lens, 6 elements, 38.1 to 116.52 mm, f/5 to 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (3.247, 16.772, 7.802621),
    2: (11.861, 7.865, 33.381429),
    3: (18.35, 2.574, 73.023722),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.16689, -3.37964e-06, -4.18889e-08, 3.57489e-10, -3.91696e-12),
    7: (-0.97484, -8.62646e-07, 1.66534e-06, -9.15615e-08, 1.95259e-09),
    9: (-0.31011, 5.5029e-05, -1.40617e-06, 8.81296e-08, -1.85552e-09),
    11: (-0.45746, -4.63952e-05, 1.01851e-07, -1.03655e-09, 3.01739e-12),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (22.173, 4.199, 1.84666),  # 1
        (15.965, 0.1, None),
        (11.864, 3.019, 1.51742),
        (20.558, d4, None),
        (0.0, 1.594, None),  # 5
        (-10.475, 2.845, 1.834),
        (-17.44, 0.1, None),
        (38.134, 3.333, 1.48749),
        (-11.815, d9, None),
        (-23.676, 3.484, 1.68893),  # 10
        (-17.817, 0.8, None),
        (-15.008, 1.6, 1.62041),
        (204.996, d13, None),  # 13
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
