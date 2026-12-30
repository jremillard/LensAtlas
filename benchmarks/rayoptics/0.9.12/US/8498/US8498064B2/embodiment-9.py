"""Camera lens, 4 elements, 4.106 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11
    2: (-11.2, 0.0, 0.212, 0.0, -0.252, 0.0, 0.221, 0.0, -0.0989, 0.0),
    3: (9.49, 0.0, 0.0513, 0.0, -0.0863, 0.0, 0.0951, 0.0, -0.0408, 0.0),
    4: (0.0, 0.0175, 0.0355, 0.00914, -0.0421, -0.0326, 0.0992, 0.0162, -0.0389, 0.0),
    5: (1.36, 0.0103, 0.0246, 0.0286, -0.0153, -0.00977, 0.0353, -0.0275, 0.0222, 0.0),
    6: (1.94, 0.037, 0.0815, -0.133, 0.025, -0.0162, 0.0238, 0.00509, -0.00884, 0.0),
    7: (-0.177, -0.0228, -0.0538, 0.17, -0.137, 0.0347, -0.0149, 0.0149, 0.00501, -0.00428),
    8: (-4.66, -0.167, -0.215, 0.113, 0.0144, 0.00884, -0.0041, -0.00292, -9.4e-05, 0.000347),
    9: (-3.21, -0.105, -0.113, 0.127, -0.0314, -0.00524, 0.00117, 0.00091, -0.000205, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.16, None),  # 1
    (1.835, 0.763, 1.535),
    (-5.223, 0.03, None),
    (-8.082, 0.43, 1.614),
    (4.013, 0.931, None),  # 5
    (-5.185, 0.894, 1.535),
    (-1.849, 0.1, None),
    (1.599, 0.65, 1.535),
    (0.772, 0.382, None),
    (0.0, 0.1, 1.518),  # 10
    (0.0, 0.7, None),  # 11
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
