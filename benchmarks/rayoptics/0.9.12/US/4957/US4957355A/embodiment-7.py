"""Camera lens, 11 elements, 18.435 mm, f/3.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.92  # no value depends on it

POSITIONS = {  # object distance, d16, d19
    1: (1e10, 3.467, 37.958),
    2: (204.265, 1.92, 39.505),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -4.541e-05, -1.53e-07, 2.059e-09, -1.569e-11),
}  # fmt: skip


def rows(d16, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (39.376, 1.6, 1.79668),  # 1
        (23.866, 4.3, None),
        (30.826, 7.2, 1.6516),
        (149.984, 0.1, None),
        (18.801, 1.0, 1.79668),  # 5
        (10.219, 4.7, None),
        (28.207, 1.0, 1.62041),
        (12.302, 2.5, None),
        (105.563, 1.2, 1.62041),
        (19.563, 11.8, 1.69911),  # 10
        (-22.773, 2.0, None),
        (-23.365, 4.5, 1.64831),
        (-17.244, 1.2, 1.86074),
        (90.144, 0.4, None),
        (96.165, 3.0, 1.66755),  # 15
        (-19.675, d16, None),
        (-58.405, 5.2, 1.59319),
        (-11.825, 1.4, 1.86074),
        (-14.529, d19, None),  # 19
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
