"""Zoom lens, 7 elements, 6.12 to 29.4 mm, f/2.55 to 5.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (25.33, 2.02, 1.55, 0.9996808),
    2: (6.17, 10.63, 3.75, 1.003921),
    3: (1.2, 25.97, 5.01, 1.016859),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.21, -0.0002183, 8.1953e-07, -9.2255e-08, 6.7644e-10),
    6: (-14.9562, 0.0011095, -2.0903e-05, 1.0712e-06, 3.2104e-09),
    7: (-0.1019, 0.00039137, 9.7574e-06, -6.948e-08, 4.1396e-08),
    10: (0.014, 0.00027213, 1.9577e-05, -8.937e-07, 6.7425e-08),
    13: (0.0, -0.0010251, 5.6208e-05, -1.0253e-06, 1.8728e-08),
    14: (0.0, -0.0012958, 8.0593e-05, -1.9831e-06, 4.1178e-08),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-57.9168, 1.1, 1.76802),  # 1
        (7.6241, 2.5, None),
        (14.8063, 2.1576, 1.84666),
        (50.2409, d4, None),
        (0.0, 0.8, None),  # 5
        (13.1884, 1.9014, 1.6935),
        (-840.7341, 0.1, None),
        (6.4514, 3.3914, 1.48749),
        (71.1543, 3.1, 1.82114),
        (5.1286, 2.7667, None),  # 10
        (9.7367, 2.9, 1.6668),
        (25.9941, d12, None),
        (23.4382, 2.0449, 1.58313),
        (-58.1099, d14, None),
        (0.0, 0.95, 1.54771),  # 15
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),
        (0.0, d18, None),  # 18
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
