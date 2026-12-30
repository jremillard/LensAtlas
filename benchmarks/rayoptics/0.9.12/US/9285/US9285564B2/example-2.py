"""Projection lens, 6 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.051  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 2.3142, -4.3386, 2.7167, -0.035988, -1.1532, -0.47941, 1.0746),
    2: (0.0, 2.1512, -1.7147, -3.0047, 0.70391, 1.1936, -0.20729, -2.8116),
    11: (0.0, 0.04956, -0.36276, 0.35599, -0.11875, -0.1808, -0.10866, 0.056967),
    12: (0.0, 0.28145, -0.56175, 0.50825, 0.074405, -0.29603, -0.13837, 0.09571),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (43.504, 0.15, 1.491),  # 1
    (0.884, 0.05, None),
    (0.66, 0.27, 1.8467),
    (1.381, 0.23, None),
    (0.0, 0.2, None),  # 5
    (-0.417, 0.05, 1.7847),
    (1.36, 0.43, 1.6516),
    (-0.755, 0.01, None),
    (2.642, 0.34, 1.7725),
    (-1.496, 0.01, None),  # 10
    (4.054, 0.22, 1.491),
    (-2.699, 0.26, None),
    (0.0, 1.49, 1.8467),
    (0.0, 0.08, 1.5163),
    (0.0, 0.01706169, None),  # 15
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
