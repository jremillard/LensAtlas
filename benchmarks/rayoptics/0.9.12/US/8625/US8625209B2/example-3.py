"""Camera lens, 9 elements, 40 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d11, d18
    1: (1e10, 1.18314, 16.51911, 46.008324),
    2: (44.4385, 9.52138, 10.89505, 48.689304),
    3: (2.9546, 17.27378, 6.76689, 50.032541),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (2.6913, -4.44731e-05, 1.55016e-08, -8.34543e-10, 4.47883e-13),
    9: (70.6641, -4.22998e-05, 1.07281e-07, -3.85959e-09, 2.63986e-11),
}  # fmt: skip


def rows(d6, d11, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (24.1863, 6.0, 1.79504),  # 1
        (58.875, 1.0, None),
        (68.1995, 2.0, 1.743997),
        (13.4885, 5.0, None),
        (-387.597, 1.5, 1.620411),  # 5
        (31.0506, d6, None),
        (24.5747, 3.0, 1.62299),
        (471.9307, 6.9485, None),
        (-112.8792, 5.0, 1.7725),
        (-11.0458, 2.0, 1.66446),  # 10
        (205.9194, d11, None),
        (0.0, 2.0, None),
        (-248.9403, 3.5, 1.5168),
        (-27.1694, 0.2717, None),
        (61.5115, 3.5, 1.49782),  # 15
        (-55.2687, 3.9511, None),
        (23.7808, 1.5, 1.75692),
        (17.8693, d18, None),  # 18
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
