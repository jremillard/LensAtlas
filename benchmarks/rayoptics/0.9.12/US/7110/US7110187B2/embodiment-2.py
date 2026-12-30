"""Zoom lens, 7 elements, 6.12 to 29.4 mm, f/2.59 to 6.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (24.09, 3.83, 1.89, 1.010557),
    2: (5.65, 12.39, 4.33, 1.010135),
    3: (1.0, 28.26, 5.26, 1.010896),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.21, -0.00017277, -1.061e-06, -3.5567e-08, -5.6566e-10),
    6: (-14.9562, 0.00079163, -2.0792e-05, 6.2009e-07, -4.832e-09),
    7: (-0.1019, 1.3254e-05, 5.2361e-06, -2.4081e-07, 9.9448e-09),
    13: (0.0, -0.0012564, 0.00010687, -4.2596e-06, 7.8329e-08),
    14: (0.0, -0.001699, 0.00014652, -5.8322e-06, 1.0655e-07),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (3821.6144, 1.1, 1.8061),  # 1
        (7.0024, 2.5346, None),
        (12.6271, 2.0798, 1.92286),
        (27.4692, d4, None),
        (0.0, 0.8, None),  # 5
        (13.3331, 1.9, 1.58313),
        (-58.2694, 0.1, None),
        (8.0293, 3.5504, 1.6968),
        (-10.5393, 2.0, 1.801),
        (5.2977, 1.4479, None),  # 10
        (12.0406, 2.6, 1.6968),
        (73.67, d12, None),
        (16.5116, 2.3, 1.497),
        (-267.8961, d14, None),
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
