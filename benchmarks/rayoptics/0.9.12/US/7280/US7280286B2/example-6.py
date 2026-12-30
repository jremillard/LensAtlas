"""Zoom lens, 17 elements, 18.5 to 131 mm, f/3.6 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.92  # no value depends on it

POSITIONS = {  # d5, d14, d19, d23, d30
    1: (1.9, 22.13, 2.56, 12.81, 38.070247),
    2: (24.96, 9.88, 10.38, 4.99, 53.868497),
    3: (49.71, 3.31, 14.27, 1.1, 66.517395),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.211e-06, -2.4658e-08, 4.8081e-11, -4.1934e-14),
    28: (0.0, -1.195e-05, -1.9057e-09, -1.206e-10, 6.816e-13),
}  # fmt: skip


def rows(d5, d14, d19, d23, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (223.8523, 2.0, 1.801),  # 1
        (55.2795, 8.1, 1.48749),
        (-337.1774, 0.1, None),
        (58.3431, 5.1, 1.6968),
        (612.9255, d5, None),  # 5
        (62.8256, 0.15, 1.55389),
        (59.8339, 1.2, 1.7725),
        (13.3582, 6.5, None),
        (-30.3165, 1.0, 1.7859),
        (63.2494, 0.3, None),  # 10
        (32.1581, 4.3, 1.84666),
        (-32.1581, 0.4, None),
        (-25.5055, 1.0, 1.79952),
        (2360.3162, d14, None),
        (49.7499, 2.7, 1.64),  # 15
        (-34.825, 0.1, None),
        (27.6293, 3.7, 1.48749),
        (-27.6293, 1.0, 1.84666),
        (-539.4372, d19, None),
        (-36.7502, 1.0, 1.7725),  # 20
        (23.2312, 0.09, None),
        (23.887, 2.1, 1.84666),
        (92.1856, d23, None),
        (106.3941, 4.6, 1.49782),
        (-24.6292, 0.1, None),  # 25
        (53.6511, 5.2, 1.48749),
        (-25.5245, 1.2, None),
        (-24.8022, 0.09, 1.55389),
        (-23.6209, 1.2, 1.801),
        (-113.9655, d30, None),  # 30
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
