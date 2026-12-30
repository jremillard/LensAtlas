"""Zoom lens, 7 elements, 38.9 to 111.94 mm, f/3.62 to 9.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (4.081, 12.573, 9.669172),
    2: (9.883, 6.352, 32.04827),
    3: (15.936, 2.88, 64.05874),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    5: (0.0, 0.0, -0.00010126723, 0.0, -1.0718036e-06, 0.0, 7.3987697e-10, 0.0, 5.6968173e-11, 0.0, -1.441422e-12, 0.0, 5.8742733e-16, 0.0, 5.1688259e-17),
    6: (0.0, 0.0, -7.8735391e-05, 0.0, -1.6288561e-06, 0.0, 2.2410632e-08, 0.0, -1.9247309e-10, 0.0, -1.4501733e-12, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, -0.00034470686, 0.00023008151, -4.0972197e-05, 4.2710106e-06, 7.1600003e-08, -4.2456378e-08, -3.9633816e-10, 3.1118291e-10, 7.2490426e-12, -1.8483754e-12, 5.4285163e-16, 5.7168123e-16, 8.9417486e-17, 1.018828e-17),
    12: (0.0, -0.00032130132, 0.0001190451, -1.2503235e-05, -2.8083488e-07, 3.7825719e-08, 3.8436424e-08, -6.3265745e-09, 1.1170748e-10, 2.8043181e-11, -1.4326286e-12, -1.4113636e-15, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-20.058, 1.513, 1.7725),  # 1
        (-34.58, 0.388, None),
        (-1117.518, 4.08, 1.48749),
        (-22.622, d4, None),
        (21.932, 2.249, 1.84666),  # 5
        (17.785, 6.213, None),
        (-418.48, 4.204, 1.48749),
        (-14.788, 0.86, None),
        (107.418, 1.36, 1.48749),
        (-272.028, d10, None),  # 10
        (-26.549, 4.08, 1.5834),
        (-17.15, 2.721, None),
        (-12.101, 1.009, 1.7725),
        (-147.813, d14, None),  # 14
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
