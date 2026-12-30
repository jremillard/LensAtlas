"""Converter lens, 15 elements, 90.88 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    29: (0.0, 0.00016106, 1.1671e-06, -3.7998e-08, 4.248e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (100.95778, 3.0, 1.80518),  # 1
    (70.71094, 12.0, 1.497),
    (1593.6451, 0.3, None),
    (56.75897, 10.0, 1.497),
    (139.20762, 69.69804, None),  # 5
    (-123.13799, 2.5, 1.68893),
    (-34.91135, 1.5, 1.83481),
    (13.40252, 3.2, 1.72151),
    (46.80575, 3.45156, None),
    (0.0, 1.0, 1.5168),  # 10
    (0.0, 2.78682, None),
    (24.48279, 1.3, 1.804),
    (9.03807, 2.75, None),
    (-64.22243, 1.1, 1.62041),
    (16.64281, 0.6, None),  # 15
    (13.25307, 2.5, 1.84666),
    (31.08525, 3.01286, None),
    (0.0, 1.0, None),
    (25.87268, 2.2, 1.804),
    (-53.10268, 0.2, None),  # 20
    (10.85583, 3.9, 1.6393),
    (-16.3258, 4.0, 1.7847),
    (8.29724, 0.9, None),
    (104.53267, 1.95, 1.48749),
    (-30.45893, 4.45, None),  # 25
    (16.98763, 2.25, 1.8044),
    (41.3698, 20.53954, None),
    (132.1518, 2.5, 1.60602),
    (-36.47286, 1.0, None),
    (0.0, 2.59, 1.5168),  # 30
    (0.0, 1.5, None),
    (0.0, 0.75, 1.5168),
    (0.0, 1.41108, None),  # 33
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
