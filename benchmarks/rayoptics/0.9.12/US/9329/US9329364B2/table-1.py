"""Wide-angle lens, 5 elements, 1.5886 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.079  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0717, -0.0328, -0.0035, -0.0004, 0.0004, -0.0001),
    4: (-1.5426, 0.0285, 0.0128, -0.018, 0.0055, 0.0),
    6: (0.7941, -0.0417, -0.1554, 0.279, -0.4209, 0.0),
    7: (0.1012, 0.0579, -0.0521, 0.0453, -0.0225, 0.0),
    8: (4.7773, -0.1497, -0.0224, -0.0157, 0.0214, 0.0),
    9: (-5.6588, -0.0376, 0.0031, 0.001, -0.0008, 0.0),
    10: (-2.2398, 0.0027, -0.0039, 0.0026, -0.0003, 0.0),
    11: (-1.0633, -0.0035, -0.0002, 0.0011, 0.0005, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.4485, 1.0, 1.716),  # 1
    (2.5624, 1.3482, None),
    (2.5246, 0.5, 1.534),
    (1.3272, 1.649, None),
    (0.0, 1.0993, None),  # 5
    (2.5374, 1.3083, 1.534),
    (-1.2429, 0.3902, None),
    (-2.8446, 0.8, 1.642),
    (1.6747, 0.1404, None),
    (3.346, 1.9107, 1.534),  # 10
    (-1.8393, 0.1, None),
    (0.0, 0.7, 1.517),
    (0.0, 1.3297, None),  # 13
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
