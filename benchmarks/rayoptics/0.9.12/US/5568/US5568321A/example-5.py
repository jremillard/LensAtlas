"""Zoom lens for a camera, 13 elements, 36.29 to 193.26 mm, f/5.4 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d24
    1: (1.38, 19.51, 7.78, 41.1217),
    2: (22.88, 1.09, 4.74, 71.0205),
}

ASPHERES = {  # surface: K, A4, A6, A8
    21: (0.0, 1.87375e-05, -2.51628e-08, -3.22516e-10),
}  # fmt: skip


def rows(d5, d13, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (73.795, 2.1, 1.84666),  # 1
        (41.694, 7.75, 1.60311),
        (-514.247, 0.12, None),
        (33.173, 5.6, 1.48749),
        (132.582, d5, None),  # 5
        (149.808, 1.2, 1.804),
        (13.669, 4.54, None),
        (-45.17, 1.15, 1.83481),
        (67.369, 0.37, None),
        (24.538, 5.05, 1.84666),  # 10
        (-48.367, 0.53, None),
        (-27.544, 1.15, 1.7725),
        (100.068, d13, None),
        (0.0, 1.0, None),
        (24.897, 2.6, 1.6516),  # 15
        (-69.784, 0.12, None),
        (20.495, 3.86, 1.48749),
        (-20.495, 1.1, 1.834),
        (38.164, d19, None),
        (56.088, 3.0, 1.58313),  # 20
        (-20.092, 4.32, None),
        (-32.691, 5.5, 1.53256),
        (-9.939, 1.3, 1.7725),
        (-151.853, d24, None),  # 24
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
print(json.dumps(out))
