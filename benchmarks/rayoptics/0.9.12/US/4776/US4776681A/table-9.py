"""Projection lens for a television tube, 78 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.15e-06, 2.969e-10, 4.509e-13, -2.485e-16, 1.182e-19, -2.974e-23),
    2: (0.0, -1.471e-06, 6.231e-10, 3.104e-14, 1.427e-16, -7.749e-20, 1.15e-23),
    5: (-1.0, 1.369e-06, 4.434e-10, 4.55e-13, 8.954e-17, -1.127e-19, 5.257e-23),
    6: (-1.0, 1.816e-06, 9.665e-10, 6.075e-14, 2.914e-16, 1.631e-20, 1.263e-23),
    7: (0.01, -7.748e-06, 1.315e-08, -1.146e-11, 6.217e-15, 2.791e-18, 8.71e-22),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-671.234, 8.0, 1.492),  # 1
    (-207.481, 32.506, None),
    (73.416, 20.0, 1.527),
    (-205.356, 10.32, None),
    (497.492, 9.0, 1.492),  # 5
    (-184.865, 48.788, None),
    (-39.698, 3.5, 1.586),
    (-42.0, 7.0, 1.432),
    (0.0, 0.0, None),  # 9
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
