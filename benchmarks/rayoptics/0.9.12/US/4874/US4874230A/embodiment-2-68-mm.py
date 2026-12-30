"""Zoom lens, 7 elements, 68 mm, f/5.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    14: (0.0, -0.014938, 0.000189104, -8.34206e-05, 2.8779e-07, 3.83099e-07, -1.15935e-09, 2.19512e-09, -6.18675e-10, -6.82265e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.338, 2.54, 1.7725),  # 1
    (33.153, 1.11, None),
    (-29.725, 1.0, 1.80518),
    (-95.448, 1.24, None),
    (13.408, 0.95, 1.76182),  # 5
    (10.403, 1.3, None),
    (116.171, 1.64, 1.54041),
    (-23.485, 1.0, None),
    (0.0, 1.01, None),
    (2988.989, 2.67, 1.4059),  # 10
    (-12.161, 0.79, None),
    (-9.853, 4.25, 1.5927),
    (-10.508, 3.4, None),
    (-12.7343, 1.4, 1.60311),
    (2379.41, 31.99349, None),  # 15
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
