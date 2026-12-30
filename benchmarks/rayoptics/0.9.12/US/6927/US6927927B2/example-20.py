"""Miniature camera lens, 3 elements, 2.357 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.08239, -0.00051231, -0.031114, 0.020505),
    2: (0.0, -0.22908, 0.19307, -0.66911, 1.1352),
    4: (0.0, -0.31044, -0.13877, 0.59855, -3.4008),
    5: (0.0, 0.19846, 0.34588, -1.0718, 2.2259),
    6: (-0.85706, 1.6786, 0.77941, -2.1235, 2.9745),
    7: (-0.77975, 0.51811, 0.40947, -0.41631, 0.19224),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.284, 0.988, 1.53048),  # 1
    (8.603, 0.249, None),
    (0.0, 0.231, None),
    (2.351, 1.0, 1.53048),
    (-0.806, 0.367, None),  # 5
    (-0.328, 0.7, 1.5834),
    (-0.557, 0.2, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.3326273, None),  # 9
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
