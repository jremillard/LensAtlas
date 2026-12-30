"""Projection lens with small lateral color for a small panel, 13.4 mm, F/3, table 1F. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.6  # nm
STOP = 6
EPD = 0.67  # no value depends on it
DISTANCE = 990.756  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.8835e-07, 8.6676e-09, -7.2453e-11, 6.4925e-14, 1.3523e-16, -8.8201e-20),
    2: (-0.87623, 2.4575e-05, -3.7278e-08, 1.5002e-09, -7.8715e-12, -1.4516e-14, 1.2247e-16),
    13: (0.0, 1.3615e-05, 2.073e-08, -1.4448e-10, 6.7018e-13, -1.523e-15, 1.9444e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (93.5739, 3.32, 1.49174),  # 1
    (10.989, 17.65325, None),
    (-92.4844, 1.66, 1.713),
    (50.9108, 5.395, 1.69894),
    (-37.1377, 15.97087, None),  # 5
    (0.0, 16.67433, None),
    (0.0, 7.885, 1.48749),
    (-17.5555, 1.66, 1.80518),
    (-46.0739, 0.415, None),
    (71.5714, 8.3, 1.58913),  # 10
    (-31.645, 0.415, None),
    (-315.3373, 4.98, 1.5333),
    (-47.4483, 5.58566, None),
    (0.0, 30.0, 1.5168),
    (0.0, 2.75, 1.45846),  # 15
    (0.0, 5.01569, None),  # 16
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
