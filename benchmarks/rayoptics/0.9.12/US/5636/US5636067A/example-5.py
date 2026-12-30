"""Camera lens, 5 elements, 35.01 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d11
    1: (1e10, 3.932, 20.721745),
    2: (310.05, 4.205, 25.108),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.2914e-05, -2.3788e-07, 5.1369e-11, -1.0904e-11),
    9: (0.0, 9.9727e-06, -1.3171e-07, 2.1854e-09, 6.2625e-13),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (13.718, 5.248, 1.804),  # 1
        (115.0867, 0.299, None),
        (61.734, 1.169, 1.68893),
        (9.1649, d4, None),
        (0.0, 1.731, None),  # 5
        (33.5681, 5.005, 1.7725),
        (-13.1356, 0.297, None),
        (-14.4832, 0.9, 1.53256),
        (22.0822, 1.326, None),
        (63.0683, 1.651, 1.56907),  # 10
        (-212.3887, d11, None),  # 11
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
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
