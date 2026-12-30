"""Miniature camera lens, 3 elements, 3.97 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.172, 0.010229, 0.032835, -0.078157, 0.20314, 0.67879, -4.5194, 10.374, -11.039, 4.6803),
    2: (10.3044, 0.014488, -0.07886, 0.75269, -4.7719, 18.486, -45.306, 68.136, -57.281, 20.726),
    3: (-92.7617, -0.84271, 7.9031, -85.539, 739.87, -4807.2, 20907.0, -55820.0, 79951.0, -44546.0),
    4: (-38.65, 0.47174, 0.61824, -15.468, 180.84, -1392.1, 6824.2, -20468.0, 34131.0, -24183.0),
    5: (-30.9441, 0.043473, -0.20655, 1.7419, -8.1405, 23.664, -41.896, 43.834, -24.857, 5.8834),
    6: (-99.0, -0.044013, -0.16813, 0.74294, -2.5475, 5.4657, -7.0315, 5.2374, -2.0555, 0.32601),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.9733, 0.6158, 1.53),  # 1
    (3.106, 0.706, None),
    (-2.2847, 0.24, 1.62),
    (-101.095, 0.6129, None),
    (-5.2282, 0.31, 1.53),  # 5
    (-100.5508, 0.4059, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4044, None),  # 8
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
