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
    1: (0.6002, 12.7187, 6.4669, 23.29995),
    2: (8.872, 3.467, 7.446, 23.30019),
    3: (14.853, 4.077, 0.856, 23.30025),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -2.0399e-07, -2.614e-10, -4.9659e-13, 0.0),
    18: (0.0, -1.0649e-05, 4.649e-08, 7.5166e-10, 5e-14),
}  # fmt: skip


def rows(d5, d10, d12, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (85.0712, 1.16, 1.80518),  # 1
        (29.758, 8.0, 1.62374),
        (-163.7286, 0.17, None),
        (26.071, 6.0, 1.49109),
        (191.4729, d5, None),  # 5
        (29.233, 1.04, 1.72916),
        (11.6601, 3.95, None),
        (-20.4964, 1.04, 1.6968),
        (16.423, 3.1, 1.84666),
        (174.3451, d10, None),  # 10
        (-16.6009, 1.0, 1.6968),
        (-25.4742, d12, None),
        (104.7398, 2.6726, 1.762),
        (-45.1397, 0.6433, None),
        (0.0, 2.0, None),  # 15
        (19.414, 4.6702, 1.6968),
        (-61.1447, 3.2247, None),
        (-19.2492, 1.4025, 1.84666),
        (19.4429, 5.8839, None),
        (334.8746, 3.9217, 1.56873),  # 20
        (-15.6686, 0.1342, None),
        (29.9458, 3.901, 1.56873),
        (-56.2051, d23, None),  # 23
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
