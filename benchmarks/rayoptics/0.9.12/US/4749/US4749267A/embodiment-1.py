"""Zoom lens, 12 elements, 14 to 42 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.7  # no value depends on it

POSITIONS = {  # d5, d10, d12, d23
    1: (0.6005, 12.2489, 7.5084, 23.301427),
    2: (9.324, 3.639, 7.393, 23.301636),
    3: (15.617, 3.876, 0.856, 23.301045),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -1.9088e-05, -5.1486e-08, 3.3866e-10, 5e-14),
}  # fmt: skip


def rows(d5, d10, d12, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (91.0802, 1.16, 1.80518),  # 1
        (30.2915, 7.3, 1.62012),
        (-258.6038, 0.17, None),
        (30.2583, 5.6, 1.62374),
        (203.5944, d5, None),  # 5
        (27.3251, 1.04, 1.734),
        (11.8094, 3.95, None),
        (-23.1741, 1.04, 1.6968),
        (15.5878, 3.1, 1.84666),
        (162.3555, d10, None),  # 10
        (-16.3682, 1.0, 1.6968),
        (-27.695, d12, None),
        (110.1269, 2.6726, 1.757),
        (-43.5026, 0.6433, None),
        (0.0, 2.0, None),  # 15
        (20.5138, 4.9219, 1.6968),
        (-106.5718, 3.2576, None),
        (-23.2475, 1.4025, 1.84666),
        (21.0405, 6.0991, None),
        (372.7992, 3.9223, 1.56873),  # 20
        (-15.7166, 0.1342, None),
        (26.3505, 3.9299, 1.56873),
        (-101.39, d23, None),  # 23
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
