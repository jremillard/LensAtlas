"""US9746658B2/objective-20: microscope objective, 26 elements, 9 mm, NA 1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 26.1

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-18.5319, 1.484e-07, 0.0, 0.0, 0.0),
    9: (-0.0104, 1.169e-06, 1.636e-08, 9.606e-11, 0.0),
    10: (-3.285, 1.357e-05, -9.443e-08, 2.053e-10, 0.0),
    11: (-92.9382, 9.24e-06, -1.262e-07, 2.565e-10, 0.0),
    28: (-0.434, -2.27e-07, -1.494e-11, 4.829e-15, 0.0),
    34: (-92.9161, -2.085e-08, 3.402e-11, 1.112e-14, 0.0),
    35: (-0.7052, -1.849e-08, 1.547e-11, 1.063e-14, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (180.0961, 4.428, 1.88306),  # 1
    (-112.0266, 0.179, None),
    (42.7157, 3.952, 1.63779),
    (94.2453, 0.762, None),
    (24.7079, 3.515, 1.73806),  # 5
    (34.5889, 0.8, 1.88306),
    (20.6189, 6.143, None),
    (52.3966, 0.8, 1.75504),
    (20.0794, 6.746, None),
    (-29.8465, 0.8, 1.61803),  # 10
    (497.5063, 32.508, None),
    (61.1012, 2.764, 1.73806),
    (150.7254, 0.8, 1.49702),
    (35.478, 12.898, None),
    (-17.8456, 3.874, 1.73806),  # 15
    (-51.6704, 8.297, 1.49702),
    (-37.1811, 0.1, None),
    (-114.8265, 24.782, 1.43876),
    (-26.0501, 2.177, 1.63779),
    (-32.517, 0.1, None),  # 20
    (-141.2766, 15.109, 1.43876),
    (-38.1549, 0.8, 1.75504),
    (-83.7721, 0.1, None),
    (107.8277, 32.698, 1.43876),
    (-44.4911, 0.8, 1.75504),  # 25
    (-185.5705, 4.869, 1.84676),
    (-112.6466, 0.1, None),
    (99.6579, 12.359, 1.43876),
    (0.0, 2.027, None),
    (399.1036, 22.136, 1.43876),  # 30
    (-77.5618, 2.488, 1.63779),
    (131.1968, 29.394, 1.43876),
    (-84.4233, 0.1, None),
    (902.432, 8.203, 1.5691),
    (-206.0617, 0.1, None),  # 35
    (90.602, 9.249, 1.5691),
    (211.5322, 0.127, None),
    (29.8689, 24.266, 1.5691),
    (34.1464, 2.533, None),
    (14.9779, 13.099, 1.88306),  # 40
    (7.9038, 2.192, 1.51635),
    (0.0, 0.655, 1.51486),
    (0.0, 0.17, 1.52347),
    (0.0, 0.0, None),
]


def build(rows, distance=1e10, first=1):  # first: number in the lens
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == min(STOP, len(rows)):
            sm.set_stop()
        if first + number - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + number - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
print(json.dumps(out))
