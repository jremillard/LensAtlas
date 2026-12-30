"""Dot projector lens, 2 lenses, 3.2 mm, NA 0.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.1478, -0.05491, 0.0071496, -0.48775, 0.46674, 2.228, -7.884, 6.5804),
    2: (0.7262, 0.57693, 0.75933, 17.444, -197.7, 1647.1, -4865.4, 2175.6),
    3: (15.498, 0.0017187, 0.18159, 0.50055, -1.0146, 29.928, -97.953, 317.18),
    4: (-0.0863, 0.023711, 0.018801, 0.066387, -0.17402, 0.47586, -0.48873, 0.26749),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.9442, 1.1414, 1.79),  # 1
    (0.7524, 0.5309, None),
    (-2.1099, 1.2277, 1.53),
    (-0.8889, 1000.05, None),  # 4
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
