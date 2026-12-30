"""Dot projector lens, 2 lenses, 2.65 mm, NA 0.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.1226, 0.74576, 0.82269, -0.56806, -0.14221),
    2: (-2.4927, 0.34599, 0.82827, -0.33316, 1.1853),
    3: (2.2344, 0.090238, -0.11208, 0.086073, -0.023359),
    4: (-0.3827, 0.010819, -0.0051419, 0.00038858, 0.00097104),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-0.7496, 0.4559, 1.53),  # 1
    (-0.9698, 0.9468, None),
    (-4.2262, 1.3, 1.53),
    (-1.3123, 0.05, None),
    (0.0, 0.0, None),  # 5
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
