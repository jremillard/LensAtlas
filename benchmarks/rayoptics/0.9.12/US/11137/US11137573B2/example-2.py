"""Dot projector lens, 3 lenses, 3.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-34.357, 0.68351, 0.52701, -1.0157, 0.36591, 1.4452),
    2: (-5.1083, 0.29371, 0.25816, -0.05711, -1.5555, 3.495),
    3: (-1.3695, -0.05199, -2.1888, 0.80976, -5.2364, -0.02288),
    4: (-5.6461, 0.22615, -0.72416, 0.78852, -0.01364, 0.014131),
    5: (26.0634, -0.03434, -0.00501, -0.00381, 0.004771, -0.00103),
    6: (-2.1499, -0.07815, 0.008924, -0.00927, 0.001496, -0.00068),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-8.0467, 0.4065, 1.49),  # 1
    (-1.5944, 0.6656, None),
    (-0.5372, 0.2925, 1.53),
    (-1.5431, 0.7374, None),
    (8.8505, 0.848, 1.53),  # 5
    (-1.422, 0.05, None),
    (0.0, 500.0, None),  # 7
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
