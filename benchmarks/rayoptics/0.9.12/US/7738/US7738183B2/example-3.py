"""Zoom lens, 7 elements, 6.3 to 22.201 mm, f/2.9 to 5.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (17.31788, 6.34627, 4.45454, 0.496182),
    2: (5.25253, 16.72887, 3.17838, 0.486039),
    3: (0.95087, 26.27421, 2.73948, 0.466999),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-29.8536, 4.54933e-05, -2.77291e-07, -1.03539e-09, 1.05764e-11),
    2: (-1.41184, 0.000365801, -1.83309e-07, 1.5568e-09, -2.81133e-10),
    6: (-0.420003, 3.30837e-06, -1.0899e-06, 1.75861e-07, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (65.809, 1.55, 1.901355),  # 1
        (6.469, 2.13, None),
        (11.628, 1.8, 2.1),
        (25.073, d4, None),
        (0.0, -0.5, None),  # 5
        (5.919, 2.75, 1.83),
        (26.13, 0.65, 1.733997),
        (5.024, 1.33, None),
        (24.282, 0.6, 1.922864),
        (8.24, 1.6, 1.83),  # 10
        (-21.16, d11, None),
        (15.952, 1.75, 1.83),
        (171.4, d13, None),
        (0.0, 1.3, 1.51633),
        (0.0, d15, None),  # 15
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[12:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[12:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[12:-1])
print(json.dumps(out))
