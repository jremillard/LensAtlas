"""Projection television lens 117.55 mm f/1.07 with three lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.025983, -1.6706e-07, -1.4185e-11, -8.1843e-15, 1.352e-18),
    2: (1793.1, -5.8324e-08, 1.4525e-11, -5.727e-15, 8.1474e-19),
    5: (0.021057, -7.4476e-07, 3.353e-10, 1.0335e-13, 1.5508e-17),
    6: (-53.698, -1.265e-07, -3.9947e-11, 2.3473e-14, -1.1189e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (98.31, 19.85, 1.491),  # 1
    (21997.6, 83.08, None),
    (113.758, 14.39, 1.589),
    (-245.108, 48.41, None),
    (-55.356, 3.9, 1.491),  # 5
    (830.755, 0.5848002, None),  # 6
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
