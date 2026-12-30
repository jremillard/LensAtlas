"""Zoom lens, 7 elements, 4.51447 to 12.88959 mm, f/2.5874 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d12, d14, d19
    1: (12.81499, 2.02134, 0.66769, 1.209),
    2: (4.92338, 7.44412, 0.59868, 1.209),
    3: (2.0, 12.92512, 0.58837, 1.209),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00024509, 1.3879e-06, 9.0581e-10),
    8: (0.0, -0.00050677, -3.2077e-05, -8.7757e-07),
    12: (0.0, 0.0017107, 1.1805e-07, 8.2007e-06),
}  # fmt: skip


def rows(d6, d12, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (215200.0, 1.4495, 1.6935),  # 1
        (-255800.0, 0.2, None),
        (60.0973, 0.8, 1.757),
        (5.0935, 1.5384, None),
        (6.3074, 2.2638, 1.84666),  # 5
        (9.3748, d6, None),
        (0.0, 1.0, None),
        (4.1304, 2.5732, 1.8061),
        (-11.7751, 0.5, 1.76182),
        (3.1492, 0.7939, None),  # 10
        (4.8685, 1.466, 1.6935),
        (13.7926, d12, None),
        (24.842, 1.8696, 1.7859),
        (-16.7264, d14, None),
        (0.0, 0.8, 1.51633),  # 15
        (0.0, 1.5, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, d19, None),  # 19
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
