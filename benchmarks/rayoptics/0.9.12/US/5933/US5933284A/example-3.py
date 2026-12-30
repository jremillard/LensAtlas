"""Zoom lens, 6 elements, 24.7 to 46.8 mm, f/4.1 to 7.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (6.96, 5.37643),
    2: (3.71, 14.003725),
    3: (1.36, 25.824134),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.00031447, -0.00064514, -7.9859e-06, -7.5788e-07, 3.4274e-08),
    8: (0.0050353, -0.00034696, -7.8693e-06, 5.3257e-09, 8.935e-10),
    9: (0.0001911, 0.00014525, 4.4699e-06, -7.834e-08, 1.7827e-09),
    10: (0.00063422, -3.1335e-05, 7.5519e-07, -7.4456e-08, 1.2366e-09),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (14.129, 1.5, 1.66672),  # 1
        (24.826, 1.8, None),
        (-14.829, 0.7, 1.84666),
        (-41.122, 2.6, None),
        (26.799, 2.0, 1.62299),  # 5
        (-25.812, 0.5, None),
        (-14.699, 1.4, 1.58913),
        (-9.163, d8, None),
        (-25.932, 2.0, 1.492),
        (-20.526, 4.24, None),  # 10
        (-7.322, 1.1, 1.72916),
        (-23.179, d12, None),  # 12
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
