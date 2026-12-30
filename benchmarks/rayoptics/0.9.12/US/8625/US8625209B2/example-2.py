"""Camera lens, 10 elements, 40 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d11, d20
    1: (1e10, 1.0, 13.66598, 38.999887),
    2: (47.5259, 9.05875, 8.22089, 44.44494),
    3: (5.859, 16.14621, 4.4848, 48.18106),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (4.4028, -3.54778e-05, -1.19811e-07, 6.25359e-10, -5.81834e-12),
    9: (61.7848, -2.809e-05, 7.0281e-08, -1.61839e-09, 1.05385e-11),
}  # fmt: skip


def rows(d6, d11, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (21.8201, 4.5, 1.79504),  # 1
        (33.9496, 1.0, None),
        (30.3963, 2.0, 1.743997),
        (13.0095, 6.0, None),
        (-134.2675, 1.5, 1.620411),  # 5
        (34.2828, d6, None),
        (30.0455, 3.0, 1.62299),
        (-831.3457, 6.7884, None),
        (-103.8283, 5.0, 1.7725),
        (-12.4216, 1.0, 1.66446),  # 10
        (290.6485, d11, None),
        (0.0, 2.0, None),
        (-48.4187, 3.0, 1.5168),
        (-27.6028, 0.2717, None),
        (77.0555, 4.0, 1.49782),  # 15
        (-38.4386, 11.737, None),
        (32.4189, 1.5, 1.75692),
        (22.4877, 2.0, None),
        (-119.4108, 2.0, 1.48749),
        (-36.8363, d20, None),  # 20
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
