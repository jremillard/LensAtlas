"""Camera lens, 12 elements, 20.399 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d18, d21
    1: (1e10, 3.5, 37.896),
    2: (203.926, 1.3, 40.095),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.0, -1.09e-05, 6.489e-09, -3.739e-10, 1.233e-12),
}  # fmt: skip


def rows(d18, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (28.812, 6.5, 1.49782),  # 1
        (90.75, 0.1, None),
        (26.141, 1.0, 1.79504),
        (11.2, 5.0, None),
        (24.099, 1.0, 1.67025),  # 5
        (9.688, 4.5, None),
        (-623.994, 1.0, 1.7481),
        (14.282, 8.0, 1.6727),
        (-41.455, 0.1, None),
        (38.129, 3.5, 1.69911),  # 10
        (262.071, 1.1, None),
        (-27.367, 3.4, 1.59507),
        (-16.025, 2.75, None),
        (-90.562, 3.75, 1.78797),
        (-28.133, 1.2, 1.7847),  # 15
        (65.224, 1.05, None),
        (-428.801, 3.2, 1.50137),
        (-20.385, d18, None),
        (-150.791, 5.0, 1.62041),
        (-13.658, 1.6, 1.73046),  # 20
        (-25.895, d21, None),  # 21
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
