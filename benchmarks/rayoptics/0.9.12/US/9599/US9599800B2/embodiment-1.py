"""Zoom lens, 12 elements, 4.38 to 189.5 mm, f/3.51 to 6.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d12, d19, d21, d25
    1: (0.8, 30.36, 7.85, 2.83, 2.95, 6.45),
    2: (15.56, 9.95, 6.1, 4.25, 3.85, 13.31),
    3: (59.69, 1.4, 0.5, 11.12, 18.84, 4.61),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.278153, -8.03728e-05, -2.7681e-06, -3.05048e-08),
    14: (0.0, 0.000108506, -4.47173e-06, 0.0),
    17: (0.0, -1.61675e-05, -2.74725e-06, 0.0),
    18: (0.0, -1.96008e-05, -8.92431e-07, 0.0),
    20: (-1.82035, 2.2891e-05, 0.0, 0.0),
    21: (4.88465, 3.04587e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (102.913, 1.2, 1.834),  # 1
        (44.387, 4.55, 1.497),
        (-154.419, 0.05, None),
        (36.675, 3.05, 1.48749),
        (114.342, d5, None),  # 5
        (507.557, 0.6, 1.83481),
        (7.749, 4.4, None),
        (-20.281, 0.5, 1.804),
        (45.045, 0.05, None),
        (19.048, 1.93, 1.94595),  # 10
        (1453.932, d11, None),
        (0.0, d12, None),
        (8.625, 2.75, 1.4971),
        (-37.447, 2.59, None),
        (26.629, 0.4, 1.8061),  # 15
        (8.84, 0.89, None),
        (16.42, 1.95, 1.4971),
        (-20.553, 1.6, None),
        (0.0, d19, None),
        (-31.135, 0.7, 1.5316),  # 20
        (27.006, d21, None),
        (16.864, 2.9, 1.5316),
        (-20.985, 0.3, None),
        (-25.415, 0.7, 1.80809),
        (-46.565, d25, None),  # 25
        (0.0, 1.0, 1.51633),
        (0.0, 0.54, None),  # 27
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
