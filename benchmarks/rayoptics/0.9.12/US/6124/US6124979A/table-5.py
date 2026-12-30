"""Wide projection lens for a liquid crystal television, 21.8 mm, F/1.37, table 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 545.0  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (11.441268, 9.0499234e-06, -5.6201905e-09, 3.1693155e-12, -1.2049016e-15),
    2: (1.2263718, 8.3923887e-06, -4.0407251e-09, -1.1534393e-12, 6.1877154e-16),
    18: (62.173401, -1.4569459e-05, 9.4866586e-09, 1.2774174e-12, -3.626724e-15),
    19: (-0.54561371, 3.2846974e-06, 7.9516838e-09, -4.9922046e-12, 5.0510184e-16),
    20: (-3.1018276, 3.4424069e-05, -5.1272441e-08, 5.1093518e-11, -3.1473061e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (147.96, 4.55, 1.49345),  # 1
    (86.767, 8.4469, None),
    (44.842, 3.0, 1.51877),
    (21.182, 21.0, None),
    (30.878, 3.0, 1.51877),  # 5
    (20.7, 9.7495, None),
    (-53.871, 2.7, 1.51877),
    (500.0, 1.1884, None),
    (43.164, 5.7, 1.8553),
    (-750.0, 1.0794, None),  # 10
    (2500.0, 4.9, 1.83945),
    (-46.069, 8.9167, None),
    (-27.0, 3.0, 1.8553),
    (30.5, 18.0, 1.69988),
    (-39.041, 1.5745, None),  # 15
    (54.386, 17.5, 1.62293),
    (-100.0, 6.7988, None),
    (250.0, 8.7, 1.49345),
    (-39.0, 12.534, None),
    (-49.0, 3.3, 1.49345),  # 20
    (210.0, 0.0, 1.44712),
    (0.0, 12.85, 1.44712),
    (0.0, 0.8, 1.46624),  # 23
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
