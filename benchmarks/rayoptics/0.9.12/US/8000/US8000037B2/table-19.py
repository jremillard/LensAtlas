"""Miniature camera lens, 5 elements, 2.76 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2142, -0.05725, -0.3994, 1.641, -3.582, -8.302, 33.39, -30.42, 9.615, 2.951),
    3: (-3903.0, -0.05336, -0.5659, 2.938, -10.8, -5.647, 54.91, 13.65, -30.19, -327.1),
    4: (-100.8, -0.58, 0.5138, -6.586, 6.694, 18.6, -26.39, -139.5, -78.3, -239.5),
    5: (-10000.0, 0.1142, -0.1173, 0.04579, 0.00447, -0.006843, -0.001616, 0.001154, 0.0001103, -6.423e-05),
    6: (-2.64, 0.1523, -0.01986, -0.004479, 0.0003572, 0.0003567, -3.223e-05, 0.0, 0.0, 0.0),
    9: (-10000000.0, 0.227, -0.3289, 0.1522, -0.01753, -0.004935, 0.0005359, 0.0002729, 2.907e-05, -1.991e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.952295954, 0.35, 1.48749),  # 1
    (-4.105889586, 0.348086, 1.5737),
    (25.8190492, 0.441, None),
    (-4.865878968, 1.249, 1.5737),
    (321.3645969, 0.223074, None),  # 5
    (-1.759377165, 0.05, 1.5737),
    (0.0, 0.3, 1.48749),
    (0.0, 0.13, 1.5737),
    (15.16181409, 0.078878, None),  # 9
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
