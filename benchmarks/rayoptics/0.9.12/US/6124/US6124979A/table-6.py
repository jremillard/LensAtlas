"""Wide projection lens for a liquid crystal television, 21.8 mm, F/1.4, table 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 545.0  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (12.39664, 9.6932918e-06, -5.8600449e-09, 3.5467193e-12, -1.1651675e-15),
    2: (1.4927969, 8.5512047e-06, -4.0863171e-09, -1.1881694e-12, 7.6277011e-16),
    18: (61.316223, -1.4110056e-05, 9.727426e-09, 9.5959612e-13, -2.6249327e-15),
    19: (-0.35597545, 3.6251358e-06, 9.1730215e-09, -6.9305013e-12, 2.5503857e-15),
    20: (0.77164775, 3.6585247e-05, -4.5280469e-08, 4.7434931e-11, -3.0699276e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (147.96, 4.55, 1.49345),  # 1
    (86.767, 5.2205, None),
    (44.193, 3.0, 1.51877),
    (21.182, 23.562, None),
    (29.789, 3.0, 1.51877),  # 5
    (20.1, 9.6232, None),
    (-48.552, 3.0, 1.51877),
    (660.11, 1.1913, None),
    (43.164, 6.2, 1.8553),
    (-500.0, 1.518, None),  # 10
    (2500.0, 5.4, 1.83945),
    (-44.783, 7.9898, None),
    (-27.0, 3.0, 1.8553),
    (30.5, 17.0, 1.69988),
    (-37.021, 5.0202, None),  # 15
    (51.145, 17.5, 1.62293),
    (-150.0, 6.1451, None),
    (250.0, 8.7, 1.49345),
    (-39.0, 12.065, None),
    (-49.0, 3.3, 1.49345),  # 20
    (210.0, 0.0, 1.44712),
    (0.0, 12.6, 1.44712),
    (0.0, 1.1, 1.53994),  # 23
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
