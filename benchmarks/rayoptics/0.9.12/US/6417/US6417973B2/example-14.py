"""Zoom lens, 7 elements, 4.5 to 12.9 mm, f/2.596 to 4.535. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d13, d15, d20
    1: (11.49994, 2.53628, 0.92173, 1.20936),
    2: (3.44847, 7.27553, 1.87176, 1.210296),
    3: (1.5, 14.45109, 0.98646, 1.207012),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00040112, 2.0947e-05, -1.4672e-06),
    13: (0.0, 0.0022371, 5.3785e-05, 8.2914e-06),
}  # fmt: skip


def rows(d6, d13, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (12.0734, 0.7, 1.7859),  # 1
        (5.1454, 1.8, None),
        (32.6348, 0.7, 1.7859),
        (7.1978, 0.8, None),
        (7.2194, 1.8, 1.84666),  # 5
        (17.2322, d6, None),
        (0.0, 1.2, None),
        (5.5218, 3.0, 1.7725),
        (-14.5871, 0.2, None),
        (-10.6445, 0.7, 1.84666),  # 10
        (16.3389, 0.7, None),
        (18.1849, 1.6, 1.6935),
        (36.193, d13, None),
        (14.421, 1.8, 1.60311),
        (-33.5831, d15, None),  # 15
        (0.0, 0.8, 1.51633),
        (0.0, 1.5, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, d20, None),  # 20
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
