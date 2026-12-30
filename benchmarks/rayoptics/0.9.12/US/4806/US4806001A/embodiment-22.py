"""Endoscope objective, 6 elements, 1 mm, f/3.033. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, 0.064518, -0.0381),
    10: (0.0, 0.10921, 0.0),
    12: (0.0, 0.0082721, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.1525, 0.4507, 1.883),  # 1
    (1.2907, 1.9824, None),
    (6.0185, 0.6489, 1.72342),
    (-5.3701, 0.005, None),
    (0.0, 0.0988, None),  # 5
    (9.8733, 0.7706, 1.6583),
    (-2.1176, 0.3606, 1.80518),
    (-1.7128, 0.3216, None),
    (-1.6356, 0.2704, 1.84666),
    (-1.6634, 0.1352, None),  # 10
    (-3.0982, 0.631, 1.51633),
    (-1.5977, 0.9086, None),
    (0.0, 0.4507, 1.51633),
    (0.0, -0.07766042, None),  # 14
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
