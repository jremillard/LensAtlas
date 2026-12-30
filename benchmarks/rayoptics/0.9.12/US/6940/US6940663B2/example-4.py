"""Zoom lens, 8 elements, 39.15 to 174.94 mm, f/5.76 to 13.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d12, d16
    1: (2.0, 2.01, 13.09, 9.876165),
    2: (10.15, 1.7, 5.26, 37.810255),
    3: (13.91, 2.65, 0.59, 95.311292),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (11.586, 1.79904e-05, 2.3577e-06, -4.82302e-08, 2.7622e-09),
    12: (-0.414162, 0.000157084, 4.27373e-06, -9.03446e-08, 4.56037e-09),
    13: (37.2751, -2.10313e-05, 8.77397e-07, -1.15189e-08, -2.44649e-11),
    14: (1.68205, -0.000100065, 4.1615e-07, -8.04747e-10, -1.25287e-10),
}  # fmt: skip


def rows(d4, d7, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-63.771, 0.9, 1.84666),  # 1
        (-115.864, 0.15, None),
        (18.211, 2.4, 1.48749),
        (82.119, d4, None),
        (-118.574, 1.5, 1.805181),  # 5
        (-39.84, 0.8, 1.834807),
        (-57.201, d7, None),
        (-14.224, 0.8, 1.834),
        (-41.325, 2.17, None),
        (0.0, 1.2, None),  # 10
        (25.178, 3.0, 1.51633),
        (-15.433, d12, None),
        (-123.957, 2.6, 1.58306),
        (-36.063, 2.31, None),
        (-11.819, 1.2, 1.712995),  # 15
        (511.691, d16, None),  # 16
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
