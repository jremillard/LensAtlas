"""Zoom lens, 7 elements, 4.52278 to 13.03552 mm, f/2.5133 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d12, d14, d19
    1: (13.53208, 2.14294, 0.84554, 1.2005),
    2: (7.42223, 6.24423, 0.45979, 1.2005),
    3: (2.0, 14.00455, 0.24109, 1.2005),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00031603, -3.9521e-06, 6.0589e-08),
    8: (0.0, -0.00051306, 1.848e-08, -4.073e-06),
    12: (0.0, 0.0010356, 2.4472e-06, 4.4957e-09),
}  # fmt: skip


def rows(d6, d12, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-35980.0, 0.8, 1.6935),  # 1
        (18.1592, 0.493, None),
        (22.4692, 0.8, 1.7432),
        (5.398, 1.5765, None),
        (7.2381, 1.72, 1.84666),  # 5
        (13.8584, d6, None),
        (0.0, 1.0, None),
        (4.229112, 2.9761, 1.8061),
        (-12150.0, 0.5, 1.84666),
        (3.2233, 0.6831, None),  # 10
        (5.4229, 1.4251, 1.6935),
        (40.7916, d12, None),
        (25.5987, 1.9952, 1.8061),
        (-16.8356, d14, None),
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
