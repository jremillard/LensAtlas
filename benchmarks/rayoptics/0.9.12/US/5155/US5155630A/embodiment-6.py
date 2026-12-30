"""Video lens, 8 elements, 9.28 to 52.5 mm, f/1.86 to 1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d11, d14, d16
    1: (33.856, 3.0, 10.3, 7.0, 6.338971),
    2: (17.439, 19.417, 7.703, 9.597, 6.340093),
    3: (2.0, 34.856, 9.273, 8.027, 6.340668),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 6.3391e-05, -5.7723e-07, 1.3923e-08, -2.0292e-10, 1.1097e-12),
    11: (0.0, 4.3682e-05, -9.3706e-07, 2.2915e-08, -2.1944e-10, 7.1231e-13),
}  # fmt: skip


def rows(d4, d8, d11, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (40.516, 1.8, 1.84666),  # 1
        (23.602, 1.3, None),
        (24.894, 6.2, 1.7725),
        (5632.847, d4, None),
        (-41.757, 1.0, 1.7725),  # 5
        (11.17, 2.3, None),
        (15.567, 3.2, 1.84666),
        (28.405, d8, None),
        (0.0, 2.0, None),
        (77.449, 3.0, 1.7725),  # 10
        (-46.134, d11, None),
        (44.364, 1.7, 1.84666),
        (13.732, 5.5, 1.713),
        (-24.092, d14, None),
        (0.0, 6.0, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
