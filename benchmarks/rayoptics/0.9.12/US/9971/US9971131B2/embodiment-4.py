"""Zoom lens, 12 elements, 4.38 to 188.09 mm, f/3.58 to 6.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d12, d19, d23, d25
    1: (0.65, 29.76, 10.89, 4.0, 4.64, 4.67),
    2: (14.54, 6.71, 11.26, 4.5, 4.29, 12.04),
    3: (59.59, 1.05, 0.35, 10.42, 17.4, 5.02),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.278153, 1.65829e-05, -2.48705e-06, -1.05222e-07),
    14: (0.0, 0.000274395, -1.01879e-05, 0.0),
    17: (0.0, 0.000144799, -1.52215e-05, 0.0),
    18: (0.0, 8.40564e-05, -5.58969e-06, 0.0),
    24: (0.0, -1.78822e-05, 1.53993e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d23, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (100.857, 1.2, 1.834),  # 1
        (43.839, 4.7, 1.497),
        (-153.423, 0.05, None),
        (36.322, 3.05, 1.48749),
        (111.139, d5, None),  # 5
        (422.344, 0.6, 1.83481),
        (7.799, 4.4, None),
        (-20.25, 0.5, 1.804),
        (49.961, 0.05, None),
        (19.47, 1.93, 1.94595),  # 10
        (568.694, d11, None),
        (0.0, d12, None),
        (8.521, 2.75, 1.4971),
        (-40.517, 2.57, None),
        (25.688, 0.4, 1.83481),  # 15
        (9.017, 0.6, None),
        (15.243, 2.8, 1.4971),
        (-23.049, 0.5, None),
        (0.0, d19, None),
        (-24.911, 0.4, 1.60737),  # 20
        (26.95, 0.2, None),
        (31.107, 0.8, 1.5316),
        (114.671, d23, None),
        (17.895, 2.9, 1.5316),
        (-43.6, d25, None),  # 25
        (0.0, 1.0, 1.51633),
        (0.0, 1.0, None),  # 27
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
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
print(json.dumps(out))
