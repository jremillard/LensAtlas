"""Miniature camera lens, 3 elements, 4.5 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (11.9204, -0.0799231, 0.0348264, -0.39764, 0.425675),
    3: (-5.30315, -0.266192, 0.2377, -0.217984, 0.0783461),
    4: (-2.27857, -0.0667579, 0.175921, -0.19524, 0.0934029),
    5: (-19.7347, 0.0247475, 0.0291784, -0.0140981, 0.00253952),
    6: (-6.04971, 0.00313146, -0.000110723, 5.84522e-05, -4.99909e-06),
    7: (-19.9347, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (4.378, 1.3, 1.7143),
    (-1.276, 0.29, None),
    (-0.797, 1.0, 1.83917),
    (-3.413, 0.7, None),  # 5
    (3.086, 1.45, 1.69384),
    (9.047, 0.5, None),
    (0.0, 0.75, 1.51633),
    (0.0, 0.948332, None),  # 9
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
