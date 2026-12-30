"""Camera lens, 10 elements, 36 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d15
    1: (1e10, 2.52),
    2: (73.902, 20.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -2.5224e-05, -1.53805e-08, -2.09324e-10, 1.6032e-12),
}  # fmt: skip


def rows(d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-135.292, 1.0, 1.80809),  # 1
        (34.426, 6.07, None),
        (71.397, 3.91, 1.90043),
        (-50.803, 0.67, None),
        (-46.367, 1.0, 1.48749),  # 5
        (19.477, 6.2, 1.90043),
        (231.713, 4.35, None),
        (0.0, 3.93, None),
        (59.885, 2.22, 1.6968),
        (-868.147, 4.02, None),  # 10
        (-52.901, 5.28, 1.76802),
        (-12.0, 0.8, 1.85478),
        (77.309, 5.41, None),
        (608.518, 6.96, 1.91082),
        (-27.871, d15, None),  # 15
        (-86.302, 2.23, 2.001),
        (-54.807, 11.58, None),
        (-30.478, 1.6, 1.85478),
        (-59.303, 11.557874, None),  # 19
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
