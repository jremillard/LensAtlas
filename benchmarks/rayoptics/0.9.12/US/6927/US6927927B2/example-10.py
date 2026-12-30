"""Miniature camera lens, 3 elements, 3.469 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.67369, 0.023941, -0.00024142, 0.00087227),
    2: (1.0, 0.083403, 0.0009846, 0.049924),
    4: (0.8973, -0.011614, -0.022756, 0.0082323),
    5: (-0.7313, 0.034068, -0.014733, 0.00056763),
    6: (-1.0, -0.047058, -0.0090811, 0.001918),
    7: (-0.6487, -0.086078, 0.014913, -0.0018277),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.8, 1.322, 1.5834),  # 1
    (1.595, 0.741, None),
    (0.0, 0.442, None),
    (5.686, 1.686, 1.53048),
    (-1.141, 0.1, None),  # 5
    (18.824, 1.026, 1.5834),
    (2.039, 1.0, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.7614022, None),  # 9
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
