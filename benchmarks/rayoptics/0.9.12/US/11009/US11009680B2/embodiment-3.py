"""Miniature camera lens, 2 elements, 4.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.5907, -0.026866, -0.1006, 0.33323, -0.75091, 0.77292, -0.3353, 0.0),
    4: (-93.9573, 0.25929, -0.54325, 1.2616, -1.7981, 1.4529, -0.43921, 0.0),
    5: (1.0, -0.32181, -0.20391, 0.064304, 0.69143, -3.6078, 4.9395, -2.9799),
    6: (-99.0, -0.20839, -0.053285, 0.20902, -0.35146, 0.2936, -0.13678, 0.027386),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.21, 1.516),  # 1
    (0.0, 0.05, None),
    (1.3286, 0.7905, 1.537),
    (3.6753, 1.6364, None),
    (-4.7299, 0.4781, 1.622),  # 5
    (11.2549, 1.1212, None),  # 6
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
