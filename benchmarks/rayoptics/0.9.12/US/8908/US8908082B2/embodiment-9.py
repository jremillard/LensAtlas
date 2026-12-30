"""Miniature camera lens, 3 elements, 3.12 mm, f/3.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (4.4662667, -0.034856921, -0.13079121, 0.73944405, -5.6547557, 6.5115968, 14.080017, -34.478847, 13.556397),
    3: (-1.00000309089, 0.18477177, -0.97599194, 2.0146693, -4.1209942, 7.4302427, -16.571739, 22.591368, -12.073581),
    4: (-9.1491126, -0.082370032, -0.097205247, -0.079858599, -0.15147781, 0.078523296, 0.67552462, 0.68483699, -2.0011078),
    5: (-45.228123, -0.054430099, -2.4500921, 6.8002838, -6.1768146, -0.32403372, 2.9396123, 2.0337088, -2.6927028),
    6: (-371.47992, 1.4912258, -6.7837368, 10.297716, -6.3690944, 0.0211297, 1.0452092, 0.52959383, -0.4326614),
    7: (-5.0065507, 0.078380925, -1.6380052, 3.2215616, -2.9074321, 1.1919644, -0.040767028, -0.12597995, 0.028685612),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.02, None),  # 1
    (1.473, 0.777, 1.53156),
    (-4.205, 0.287, None),
    (-1.475, 0.485, 1.605957),
    (-1.8, 0.34, None),  # 5
    (1.61, 0.485, 1.53156),
    (0.712, 0.989, None),  # 7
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
