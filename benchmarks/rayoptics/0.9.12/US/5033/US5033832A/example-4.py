"""Zoom lens, 11 elements, 28.9 to 78.01 mm, f/4 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20
    1: (3.5, 11.05, 8.64),
    2: (9.96, 5.52, 26.78),
    3: (17.42, 2.46, 47.62),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -5.4149571e-05, -4.4937568e-08, 1.1545667e-09),
}  # fmt: skip


def rows(d6, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-67.0, 1.5, 1.834),  # 1
        (31.7, 3.52, None),
        (36.881, 5.83, 1.58913),
        (-37.372, 0.1, None),
        (83.934, 2.43, 1.6968),  # 5
        (-231.881, d6, None),
        (-23.862, 1.2, 1.83481),
        (11.718, 3.98, 1.80518),
        (-353.01, 3.48, None),
        (16.764, 6.7, 1.48749),  # 10
        (-10.853, 1.35, 1.80518),
        (-49.651, 0.6, None),
        (-249.998, 2.3, 1.73101),
        (-16.13, d14, None),
        (-40.827, 2.92, 1.80518),  # 15
        (-21.563, 2.94, None),
        (-29.948, 1.3, 1.834),
        (-133.219, 3.53, None),
        (-13.106, 1.4, 1.7725),
        (-80.809, d20, None),  # 20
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
