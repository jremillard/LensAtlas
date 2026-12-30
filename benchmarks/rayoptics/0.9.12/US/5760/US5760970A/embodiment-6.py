"""Zoom lens, 9 elements, 39.13 to 116.436 mm, f/4.8 to 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d16
    1: (1.508, 14.885, 9.0),
    2: (12.455, 6.409, 31.675),
    3: (20.818, 0.9, 67.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.1653, -3.07273e-07, -1.01476e-08, 4.55814e-11, -2.97622e-13),
    11: (-0.37757, 5.55609e-05, 3.29589e-07, -1.15953e-08, 1.85556e-10),
    14: (-0.76779, -6.48243e-05, 7.1368e-08, -8.47616e-10, -4.51241e-13),
}  # fmt: skip


def rows(d5, d11, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (23.513, 4.7, 1.84666),  # 1
        (15.959, 0.33, None),
        (13.433, 0.2, 1.52725),
        (13.66, 3.469, 1.53172),
        (27.645, d5, None),  # 5
        (0.0, 3.214, None),
        (-8.802, 1.854, 1.834),
        (-13.425, 0.1, None),
        (58.657, 3.249, 1.48749),
        (-11.091, 0.2, 1.52725),  # 10
        (-10.639, d11, None),
        (-55.653, 3.517, 1.68893),
        (-22.106, 0.412, 1.52725),
        (-29.367, 1.948, None),
        (-14.842, 1.6, 1.6935),  # 15
        (426.223, d16, None),  # 16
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
