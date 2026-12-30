"""Zoom lens, 17 elements, 28.8 to 77.46 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d21, d29
    1: (42.41, 1.78, 10.68, 50.01058),
    2: (13.39, 11.78, 6.23, 54.825385),
    3: (1.74, 21.78, 1.79, 59.639745),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 3.78122e-07, 2.31162e-10, -7.07093e-14),
    27: (0.0, -1.9333e-06, -4.86862e-09, 3.0832e-12),
}  # fmt: skip


def rows(d7, d15, d21, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (75.223, 2.2, 1.83481),  # 1
        (37.278, 16.0, None),
        (-1600.958, 2.0, 1.83481),
        (32.493, 5.5, 1.84666),
        (71.677, 1.5, None),  # 5
        (50.112, 3.0, 1.84666),
        (61.032, d7, None),
        (74.083, 1.5, 1.84666),
        (32.486, 7.5, 1.713),
        (-289.769, 0.1, None),  # 10
        (76.844, 5.5, 1.7725),
        (-151.673, 1.4, 1.84666),
        (340.344, 0.1, None),
        (54.698, 4.5, 1.7725),
        (1076.398, d15, None),  # 15
        (0.0, 1.0, None),
        (179.919, 4.1, 1.84666),
        (-29.32, 1.1, 1.7725),
        (55.441, 2.9, None),
        (-32.601, 1.1, 1.83481),  # 20
        (199.184, d21, None),
        (-146.326, 1.4, 1.84666),
        (-238.52, 3.8, 1.713),
        (-31.546, 0.1, None),
        (-92.279, 2.8, 1.6968),  # 25
        (-56.757, 0.1, None),
        (125.405, 5.0, 1.713),
        (-38.566, 1.4, 1.84666),
        (-373.726, d29, None),  # 29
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
