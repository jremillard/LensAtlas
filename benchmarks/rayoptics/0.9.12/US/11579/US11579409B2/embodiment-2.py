"""Infrared lens for driver monitoring with a glass front lens and two plastic lenses, 3 elements, 3.54 mm, f/2.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-4.813, -0.119, -0.078, 0.089, 0.037, -0.028),
    5: (-4.472, -0.27, 0.244, -0.197, 0.109, -0.02),
    6: (-2.29, -0.193, 0.102, -0.03, 0.00396, -0.000167),
    7: (-4.316, -0.1, 0.039, -0.01, 0.00115, -4.92e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.15, None),  # 1
    (2.304, 1.2, 1.7158),
    (6.706, 0.77, None),
    (-1.774, 0.85, 1.5354),
    (-1.069, 0.14, None),  # 5
    (2.044, 0.5, 1.5354),
    (1.05, 0.5, None),
    (0.0, 0.3, 1.508),
    (0.0, 0.28, None),
    (0.0, 0.4, 1.508),  # 10
    (0.0, 0.125, None),  # 11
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
