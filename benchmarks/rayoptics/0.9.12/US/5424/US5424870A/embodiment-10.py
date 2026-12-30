"""Zoom lens, 6 elements, 36.2 to 80 mm, f/3.5 to 6.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (3.0, 15.139, 7.540908),
    2: (12.664, 6.921, 23.458994),
    3: (18.878, 1.111, 44.266243),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.00067, -5.1336e-05, 3.044e-07, -6.2567e-10),
    2: (-0.00258, 2.2781e-05, -3.636e-07, -2.5279e-10),
    3: (-0.08973, 0.0001782, -4.8382e-07, 7.7747e-09),
    4: (-0.0027, 0.00010355, 6.1129e-07, 5.8086e-09),
    5: (-0.06432, -0.00041401, 2.0299e-06, 7.0886e-09),
    6: (-0.0031, -0.0001998, 7.7001e-07, 1.0354e-08),
    7: (-0.00764, 0.00010725, -1.2034e-06, 5.7116e-09),
    8: (-0.20286, 2.8962e-05, 1.3373e-06, -1.1107e-08),
    10: (1.0557, 4.1796e-05, -4.234e-09, 1.7777e-09),
    12: (-0.19453, 1.8239e-05, -1.0555e-07, 3.9118e-10),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (39.27, 1.5, 1.70055),  # 1
        (26.662, 1.0, None),
        (18.587, 3.2, 1.54072),
        (58.025, d4, None),
        (-19.231, 1.5, 1.5927),  # 5
        (79.948, 1.0, None),
        (97.895, 3.0, 1.67),
        (-12.64, 0.0, None),
        (0.0, d9, None),
        (-38.47, 2.699, 1.72342),  # 10
        (-28.392, 4.5, None),
        (-10.844, 1.799, 1.67),
        (-29.947, d13, None),  # 13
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
