"""Dot projector lens, 3 lenses, 4.5 mm, NA 0.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.9855, 0.6228, -1.4867, 0.057317, 35.337, -186.67, 405.21, -347.11),
    2: (0.0002, 0.91582, -0.89518, 1.6452, 70.438, -667.59, 1608.8, -1050.9),
    3: (16.4036, 0.15029, -19.782, 522.07, -9210.4, 89922.0, -465450.0, 990170.0),
    4: (-5.286, 0.099159, 1.1029, -116.41, 1626.3, -12207.0, 45279.0, -60913.0),
    5: (4.4258, -0.034852, 0.092948, -4.6911, 54.22, -319.07, 928.35, -1101.7),
    6: (-0.256, -0.048065, 0.012099, -0.52577, 1.9824, -4.6553, 5.455, -2.7607),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.0105, 0.5953, 1.63),  # 1
    (4363.97, 0.3477, None),
    (-1.7469, 0.28, 1.63),
    (1.0478, 0.944, None),
    (-1.2566, 0.863, 1.79),  # 5
    (-1.0098, -0.3, None),
    (0.0, 700.0, None),  # 7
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
