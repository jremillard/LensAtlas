"""Miniature camera lens, 4 elements, 4.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-8.0552, -0.022916, -0.012521, -0.01494, 0.0),
    4: (0.0, 0.06632, 0.020831, 0.0093086, 0.0),
    6: (0.0, 0.028798, -0.0032131, -0.0019396, 0.0),
    7: (1.991, -0.0010405, 0.026707, -0.005066, 0.0),
    8: (-6.0203, -0.033787, -0.0040427, 0.0029, -0.00033624),
    9: (-3.411, -0.042925, 0.0053809, -0.0002953, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (5.2266, 1.2201, 1.6779),
    (-1.8052, 0.2, None),
    (-1.4786, 0.6, 1.6727),
    (33.7345, 0.2093, None),  # 5
    (86.4611, 0.85, 1.62299),
    (-5.1116, 0.4982, None),
    (2.2029, 0.8724, 1.63854),
    (1.9068, 1.5, None),
    (0.0, 0.5, 1.51633),  # 10
    (0.0, 0.2, None),  # 11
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
