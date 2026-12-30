"""Zoom lens, 6 elements, 10 to 25 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.5  # no value depends on it

POSITIONS = {  # d3, d5, d12
    1: (1.7, 19.37, 7.490067),
    2: (20.663, 0.4, 7.505039),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 0.00037927, -1.7027e-06, 9.4522e-08),
}  # fmt: skip


def rows(d3, d5, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (22.6575, 1.4, 1.80518),  # 1
        (14.8305, 4.7, 1.60311),
        (99.5521, d3, None),
        (-41.0757, 1.4, 1.60311),
        (17.2949, d5, None),  # 5
        (7.7609, 2.8, 1.7725),
        (-33.7841, 1.0, None),
        (0.0, 1.6444, None),
        (-18.7585, 1.0, 1.80518),
        (7.4105, 0.34, None),  # 10
        (36.4353, 1.7, 1.7725),
        (-8.8037, d12, None),  # 12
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
