"""Zoom lens, 10 elements, 38.85 to 145.29 mm, f/4.66 to 8.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d14, d18
    1: (4.321, 2.521, 21.254, 6.27596),
    2: (27.233, 1.731, 10.269, 27.087369),
    3: (40.868, 0.912, 1.971, 68.371642),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.22615e-05, -1.31357e-07, 5.04914e-10, -1.41649e-11),
    16: (0.0, -1.02453e-05, -3.72588e-08, 1.70304e-10, -4.05411e-13),
}  # fmt: skip


def rows(d4, d7, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-51.2344, 2.0, 1.84666),  # 1
        (-78.6058, 0.2, None),
        (71.48, 3.791, 1.54771),
        (-89.2353, d4, None),
        (-27.6073, 1.2, 1.696797),  # 5
        (15.4225, 2.823, 1.755502),
        (753.1154, d7, None),
        (21.9395, 3.146, 1.48749),
        (-35.444, 1.2, 1.84666),
        (31.8471, 1.21, None),  # 10
        (-32364.8274, 3.243, 1.638539),
        (-17.5916, 0.2, None),
        (31.7344, 3.687, 1.52542),
        (-1565.9432, d14, None),
        (-53.9331, 4.1, 1.784702),  # 15
        (-25.9117, 3.404, None),
        (-18.1342, 2.0, 1.7865),
        (107.8747, d18, None),  # 18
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
