"""Wide-angle lens, 12 elements, 20.442 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d18, d22
    1: (1e10, 3.5, 37.886),
    2: (208.571, 1.328, 40.058),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.0, -1.043e-05, 3.801e-08, -6.003e-10, 1.742e-12),
}  # fmt: skip


def rows(d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (32.838, 5.5, 1.49782),  # 1
        (98.286, 0.1, None),
        (20.435, 1.0, 1.79504),
        (10.557, 4.5, None),
        (23.243, 1.0, 1.77279),  # 5
        (9.546, 3.8, None),
        (192.347, 1.0, 1.7481),
        (9.754, 8.0, 1.6727),
        (-54.36, 0.1, None),
        (40.298, 3.5, 1.69911),  # 10
        (224.269, 1.1, None),
        (-30.795, 3.5, 1.59507),
        (-16.084, 2.3, None),
        (-86.714, 3.75, 1.78797),
        (-18.905, 1.2, 1.7847),  # 15
        (63.203, 0.6, None),
        (-782.958, 2.5, 1.50137),
        (-18.19, d18, None),
        (-88.061, 4.0, 1.62041),
        (-16.625, 1.0, None),  # 20
        (-15.481, 1.6, 1.73046),
        (-22.97, d22, None),  # 22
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
out["bf_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
