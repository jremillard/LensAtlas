"""Endoscope objective, 4 elements, 1 mm, f/3.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.02276, -0.00071077),
    7: (0.0, -0.020373, 0.0015996),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (21.4252, 0.6582, 1.51633),  # 1
    (0.7634, 0.5806, None),
    (0.0, 1.3603, 1.51633),
    (0.0, 0.2327, None),
    (-1.8851, 1.2486, 1.883),  # 5
    (-1.9074, 0.1586, None),
    (3.3202, 0.3151, 1.84666),
    (2.0796, 1.7611, 1.58913),
    (-2.2592, 0.2194, None),
    (0.0, 0.7679, 1.51633),  # 10
    (0.0, 0.6582, None),
    (0.0, 2.1426, 1.51633),
    (0.0, -0.018527, None),  # 13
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
