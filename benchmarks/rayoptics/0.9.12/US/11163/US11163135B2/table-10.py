"""Miniature camera lens, 6 elements, 5.996 mm, f/1.816. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.00333, 0.000863, -0.000912, 0.00038, -8.36e-05),
    2: (0.0, 1.9e-05, -0.000112, -0.000264, -9.37e-05, 5e-05),
    3: (0.0, 0.00384, -0.00119, -0.00105, 3.54e-06, -8.37e-05),
    6: (0.0, 0.0386, 0.0414, -0.0296, 0.0349, 0.00125),
    7: (0.0, -0.00129, -0.00112, 0.0435, -0.0371, -2.06e-11),
    8: (0.0, 0.00997, 0.0227, 0.0173, -0.0159, -2.76e-11),
    9: (0.0, -0.0687, 0.00922, 0.00168, 0.000381, -0.000161),
    10: (0.0, -0.00675, 0.0032, -0.00445, 0.000444, 1.73e-05),
    11: (0.0, 0.0949, -0.0224, 0.00144, 0.000224, -2.47e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.943, 0.796, 1.5441),  # 1
    (3.242, 0.01, None),
    (1.864, 0.743, 1.5441),
    (6.818, 0.01, None),
    (3.896, 0.23, 1.65038),  # 5
    (1.559, 0.9, None),
    (-3.463, 0.23, 1.65038),
    (-2.859, 0.925, None),
    (-5.078, 0.25, 1.5441),
    (-14.45, 0.196, None),  # 10
    (-2.801, 0.559, 1.65038),
    (-4.549, 0.01, None),
    (0.0, 0.11, 1.5168),
    (0.0, 0.555, None),  # 14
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
