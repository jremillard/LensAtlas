"""Zoom lens, 13 elements, 36.52 to 77.42 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d13, d19, d25
    1: (16.43, 37.63, 2.64, 18.93, 40.924529),
    2: (15.33, 0.99, 19.64, 1.93, 55.936401),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.01734e-07, 1.45657e-10, 6.76429e-14, -3.01424e-16),
}  # fmt: skip


def rows(d2, d6, d13, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (69.33, 2.2, 1.7725),  # 1
        (38.49, d2, None),
        (-79.11, 1.8, 1.883),
        (54.47, 0.5, None),
        (56.11, 4.5, 1.84666),  # 5
        (5045.3, d6, None),
        (89.26, 1.5, 1.84666),
        (37.81, 8.0, 1.6516),
        (-103.33, 0.15, None),
        (74.97, 4.0, 1.6968),  # 10
        (1307.6, 0.15, None),
        (51.67, 5.0, 1.6968),
        (3317.12, d13, None),
        (0.0, 2.0, None),
        (-93.73, 3.3, 1.80518),  # 15
        (-31.23, 1.3, 1.6393),
        (77.19, 1.4, None),
        (-162.57, 1.3, 1.60323),
        (-7621.93, d19, None),
        (245.95, 1.3, 1.84666),  # 20
        (35.85, 2.7, None),
        (871.81, 3.0, 1.6968),
        (-46.11, 0.15, None),
        (41.75, 2.8, 1.7725),
        (81.22, d25, None),  # 25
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
