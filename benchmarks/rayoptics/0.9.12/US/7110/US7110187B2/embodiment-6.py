"""Zoom lens, 7 elements, 6.12 to 29.4 mm, f/2.52 to 5.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (24.94, 2.48, 1.55, 1.003719),
    2: (6.22, 11.53, 3.38, 1.006885),
    3: (1.2, 26.73, 4.84, 1.005475),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.21, -0.00021674, 1.3768e-06, -1.2739e-07, 1.0989e-09),
    6: (-14.9562, 0.00073613, -1.6406e-05, 5.4791e-07, 8.5828e-09),
    7: (-0.1019, 0.00011101, 5.5106e-06, -9.8595e-08, 2.2222e-08),
    13: (0.0, -0.00108, 5.1316e-05, -1.1275e-06, 2.28e-08),
    14: (0.0, -0.0014693, 8.1671e-05, -2.2999e-06, 4.6265e-08),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-76.8654, 1.1, 1.768),  # 1
        (7.4108, 2.5, None),
        (14.0757, 2.1293, 1.84666),
        (41.4176, d4, None),
        (0.0, 0.8, None),  # 5
        (13.799, 1.75, 1.6935),
        (-50.2826, 0.1, None),
        (6.7747, 2.45, 1.48749),
        (24.2442, 2.9616, 1.84666),
        (4.9991, 3.0, None),  # 10
        (12.4312, 2.9, 1.8061),
        (27.2223, d12, None),
        (24.1955, 2.4802, 1.58313),
        (-54.5901, d14, None),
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
