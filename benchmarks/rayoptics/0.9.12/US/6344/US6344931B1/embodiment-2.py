"""Zoom lens, 8 elements, 8.5 to 25 mm, f/2.8 to 4.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.43  # no value depends on it

POSITIONS = {  # d2, d8, d16, d18
    1: (2.4, 23.39, 5.44, -0.002853),
    2: (9.77, 11.41, 10.06, -0.005186),
    3: (9.11, 2.9, 19.22, 0.004574),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -7.645e-05, 5.543e-09, -3.871e-09),
}  # fmt: skip


def rows(d2, d8, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (62.395, 3.17, 1.48749),  # 1
        (0.0, d2, None),
        (23.741, 1.2, 1.83481),
        (8.548, 5.94, None),
        (-26.772, 1.2, 1.804),  # 5
        (42.456, 0.2, None),
        (20.447, 2.44, 1.84666),
        (856.748, d8, None),
        (0.0, 1.0, None),
        (13.191, 2.41, 1.6968),  # 10
        (-62.733, 0.71, None),
        (13.459, 2.46, 1.48749),
        (35.595, 2.12, 1.80518),
        (8.241, 1.4, None),
        (25.118, 2.01, 1.48749),  # 15
        (-22.632, d16, None),
        (0.0, 15.0, 1.51633),
        (0.0, d18, None),  # 18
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
print(json.dumps(out))
