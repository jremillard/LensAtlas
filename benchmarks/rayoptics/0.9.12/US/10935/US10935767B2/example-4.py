"""Wide-angle lens, 6 elements, 2.29 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 3
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, 0.08079, 0.08943, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 0.05733, -0.3539, 0.5452, -1.102, 0.0, 0.0, 0.0),
    5: (0.0, -0.002481, -0.6686, 1.394, -1.425, 0.0, 0.0, 0.0),
    6: (0.0, -0.09953, -0.3865, 0.5781, -0.2218, 0.0, 0.0, 0.0),
    7: (0.0, -0.2564, 0.1857, -0.05165, -0.001136, 0.0, 0.0, 0.0),
    8: (0.0, 0.01748, 0.125, -0.09787, -0.03044, 0.0, 0.0, 0.0),
    9: (0.0, 0.2157, 0.1537, -0.1432, -0.07412, -0.1109, 0.3267, -0.1616),
    10: (0.0, -0.2133, 0.2118, -0.2878, 0.3013, -0.185, 0.05764, -0.006998),
    11: (0.0, -0.08199, -0.01587, 0.01172, -0.009381, 0.001016, 0.0007069, -0.0002936),
    12: (0.0, -0.04251, -0.01777, 0.0008796, 0.006072, -0.006467, 0.0001065, 0.000541),
    13: (0.0, -0.1106, 0.02847, -0.009564, 0.003138, -0.0008436, 0.0001353, -8.052e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (25.0, 0.297, 1.5371),  # 1
    (1.427, 0.823, None),
    (0.0, 0.0, None),
    (2.525, 0.284, 1.5371),
    (-14.727, 0.028, None),  # 5
    (1.989, 0.719, 1.5371),
    (-1.765, 0.03, None),
    (-4.416, 0.234, 1.6689),
    (10.068, 0.475, None),
    (2.576, 0.733, 1.5371),  # 10
    (3.283, 0.473, None),
    (-6.086, 0.246, 1.6689),
    (4.142, 0.16, None),
    (0.0, 0.21, 1.5187),
    (0.0, 0.295, None),  # 15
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
