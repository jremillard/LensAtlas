"""Zoom lens, 9 elements, 36.499 to 101.993 mm, f/2.9 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d17
    1: (28.22, 7.213207),
    2: (11.568, 16.97413),
    3: (0.919, 34.41951),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.008267, -1.348746e-05, -6.19093e-08, -1.977751e-10, -2.7733e-13),
    17: (1.285372, 5.394611e-07, -4.647639e-08, 4.028286e-10, -7.52923e-13),
}  # fmt: skip


def rows(d4, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-67.412, 0.815, 1.863),  # 1
        (35.934, 0.925, None),
        (38.182, 3.441, 1.84666),
        (366.434, d4, None),
        (20.555, 5.581, 1.603),  # 5
        (-41.043, 0.803, 1.7725),
        (-102.177, 1.621, None),
        (0.0, 0.8, None),
        (24.46, 3.143, 1.48749),
        (-157.363, 0.671, None),  # 10
        (-44.969, 0.897, 1.874),
        (18.177, 0.461, None),
        (18.583, 9.994, 1.5263),
        (-24.705, 18.06, None),
        (-15.238, 3.09, 1.755),  # 15
        (48.195, 4.294, 1.84666),
        (-118.121, d17, None),  # 17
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
