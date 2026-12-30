"""Zoom lens, 4 elements, 39.12 to 112.7 mm, f/4.6 to 9.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (17.481, 7.931703),
    2: (9.171, 32.30377),
    3: (4.275, 73.68142),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.0, 0.0, -0.00016317927, 0.0, -6.5704021e-07, 0.0, 4.3111817e-09, 0.0, 4.7029825e-11, 0.0, -1.8644185e-12, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 0.0, -0.00012743823, 0.0, -5.9661075e-07, 0.0, 2.4140226e-08, 0.0, -1.8884792e-10, 0.0, -1.0142869e-12, 0.0, 3.0974242e-15, 0.0, 1.4984081e-17),
    5: (0.0, -0.00025655234, 0.0002000244, -4.0528325e-05, 4.7570355e-06, 8.7401961e-08, -4.6474424e-08, -7.1582188e-10, 3.2183045e-10, 8.2192802e-12, -1.6161553e-12, 3.3841061e-16, 5.936587e-16, 9.7281019e-17, 1.16619e-17),
    6: (0.0, -0.00024627092, 9.2983603e-05, -1.420563e-05, -2.7903202e-07, 4.360849e-08, 5.405482e-08, -8.1915406e-09, -3.1066538e-12, 3.5971098e-11, -8.5324018e-14, -7.8903396e-14, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (29.47, 2.5, 1.84506),  # 1
        (19.213, 4.4, None),
        (66.597, 4.9, 1.51823),
        (-13.72, d4, None),
        (-38.251, 3.3, 1.5251),  # 5
        (-23.278, 4.88, None),
        (-10.531, 1.0, 1.6968),
        (-39.448, d8, None),  # 8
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
