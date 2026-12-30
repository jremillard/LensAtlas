"""Zoom lens, 14 elements, 36.0001 to 103.1251 mm, f/3.59 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d15, d24
    1: (2.4977, 16.1129, 6.1968, 41.776),
    2: (14.1939, 9.483, 3.4099, 51.8087),
    3: (23.5059, 3.7588, 1.9262, 59.9252),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -2.224e-06, -4.205e-08, 2.705e-10, -1.013e-12),
}  # fmt: skip


def rows(d5, d12, d15, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (216.25, 2.125, 1.86074),  # 1
        (70.316, 7.5, 1.5168),
        (-120.301, 0.125, None),
        (41.828, 4.625, 1.7481),
        (97.101, d5, None),  # 5
        (42.108, 1.5, 1.67025),
        (13.749, 5.5, None),
        (-24.966, 1.25, 1.7481),
        (26.588, 2.625, 1.86074),
        (127.623, 0.125, None),  # 10
        (27.724, 1.875, 1.80458),
        (40.214, d12, None),
        (36.425, 5.5, 1.51835),
        (-16.625, 1.25, 1.80384),
        (-35.229, d15, None),  # 15
        (19.626, 6.125, 1.50137),
        (-35.873, 3.0, 1.79631),
        (41.528, 5.125, None),
        (97.121, 4.875, 1.65844),
        (-27.372, 0.125, None),  # 20
        (83.032, 3.375, 1.62041),
        (-83.032, 3.25, None),
        (-17.675, 1.25, 1.79631),
        (-74.453, d24, None),  # 24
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
