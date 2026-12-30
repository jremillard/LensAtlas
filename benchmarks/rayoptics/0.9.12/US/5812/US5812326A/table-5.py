"""Projection lens, 8 elements, 66.85 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.8658e-06, -1.3093e-10, 2.3823e-14, 5.0168e-18),
    2: (0.0, 1.7307e-06, -1.2268e-10, -2.2713e-14, -5.5619e-18),
    7: (0.0, -3.9016e-08, -1.0447e-10, 4.4163e-14, 2.6554e-18),
    8: (0.0, 3.1159e-06, 3.3139e-10, 6.7965e-14, 4.9343e-18),
    15: (-5.61147, 2.0853e-08, 9.0546e-11, -3.7248e-14, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (914.26, 8.5, 1.49018),  # 1
    (1225.54, 9.68, None),
    (15824.5, 6.1, 1.65844),
    (44.083, 35.07, None),
    (74.73, 14.73, 1.62004),  # 5
    (-168.76, 32.56, None),
    (-57.497, 5.0, 1.49018),
    (-56.828, 0.4, None),
    (-73.435, 5.02, 1.80518),
    (154.37, 18.28, 1.51633),  # 10
    (-56.244, 0.3, None),
    (-381.68, 16.98, 1.62041),
    (-61.632, 109.78, None),
    (0.0, 2.0, 1.49018),
    (-84.14, 8.0, None),  # 15
    (0.0, 3.0, 1.51633),
    (0.0, 0.0, None),  # 17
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
