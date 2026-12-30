"""Zoom lens, 8 elements, 36.2 to 101.15 mm, f/4.65 to 6.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (4.058, 14.921, 6.999),
    2: (15.078, 7.422, 24.102),
    3: (19.899, 2.0, 54.471),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.392e-05, -1.5252e-07, 6.0912e-09, -1.3008e-10),
    11: (0.0, 4.921e-05, 3.5432e-07, -1.222e-08, 1.438e-10),
    12: (0.0, 1.8776e-05, 8.9474e-08, -3.8737e-10, 4.0684e-12),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (25.2651, 1.5, 1.80518),  # 1
        (18.6495, 0.15, None),
        (17.453, 3.0, 1.6968),
        (35.7961, d4, None),
        (-23.3137, 2.0, 1.84666),  # 5
        (-9.8545, 1.2058, 1.8044),
        (249.8531, 0.8, None),
        (0.0, 2.474, None),
        (15.0672, 3.0499, 1.80518),
        (8.464, 5.5, 1.617),  # 10
        (-21.5967, d11, None),
        (-18.5056, 3.004, 1.84666),
        (-14.5515, 2.2, None),
        (-12.6494, 1.4, 1.6968),
        (-307.3199, d15, None),  # 15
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
