"""Zoom lens, 9 elements, 29.11 to 78.25 mm, f/3.28 to 7.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d17
    1: (13.43, 8.56, 10.76),
    2: (6.42, 5.24, 25.01),
    3: (0.6, 3.5, 45.05),
}

ASPHERES = {  # surface: K, A4, A6
    8: (-0.973573, 7.39608e-05, 2.07611e-07),
    12: (1.3831, 4.79295e-05, 3.54289e-07),
}  # fmt: skip


def rows(d4, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-41.868, 1.3, 1.8061),  # 1
        (18.403, 1.31, None),
        (21.8, 4.8, 1.71736),
        (-122.85, d4, None),
        (18.262, 2.5, 1.65844),  # 5
        (45.978, 1.32, None),
        (38.608, 1.2, 1.492),
        (817.758, 0.5, None),
        (100.341, 1.0, 1.72825),
        (14.183, 6.0, 1.48749),  # 10
        (-18.002, d11, None),
        (-85.035, 1.2, 1.492),
        (-244.964, 2.64, None),
        (-491.355, 4.0, 1.76182),
        (-27.053, 2.92, None),  # 15
        (-12.273, 1.2, 1.7725),
        (106.435, d17, None),  # 17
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
