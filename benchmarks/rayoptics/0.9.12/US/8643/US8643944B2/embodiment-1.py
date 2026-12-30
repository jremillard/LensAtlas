"""Infrared zoom lens, 4 elements, 14.03 to 40 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 10600.0  # nm
STOP = 5
EPD = 0.7  # no value depends on it

POSITIONS = {  # d2, d4, d6, d8, d10
    1: (11.174, 27.361, 18.252, 1.568, 17.997),
    2: (25.9, 12.635, 18.25, 1.57, 17.997),
}

ASPHERES = {  # surface: K, A4, A6
    2: (-28.4716, 7.71619e-07, -1.83338e-10),
    3: (46.833, 6.2711e-06, 8.16225e-08),
    4: (5.3703, -6.48539e-06, 8.36406e-08),
    5: (-17.5202, 5.79215e-06, -3.49341e-07),
    6: (-4.3024, -3.40467e-05, -2.12849e-07),
    8: (100.0156, 1.44689e-06, -6.95217e-09),
}  # fmt: skip


def rows(d2, d4, d6, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (81.0, 5.0, 4.0032),  # 1
        (168.0078, d2, None),
        (-101.6133, 2.0, 4.0032),
        (67.9744, d4, None),
        (37.8944, 3.0, 4.0032),  # 5
        (51.6729, d6, None),
        (49.0, 3.0, 4.0032),
        (168.5145, d8, None),
        (0.0, 1.0, 4.0032),
        (0.0, d10, None),  # 10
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
out["bf"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
