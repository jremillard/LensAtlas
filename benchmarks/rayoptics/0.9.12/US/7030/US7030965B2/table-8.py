"""Lithography lens for 157 nm with four mirrors, 4 times smaller, NA 0.845. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.6  # nm
STOP = 40
EPD = 1.0  # no value depends on it
DISTANCE = 64.644427  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 1.15614e-08, -8.98054e-14, 5.86813e-19, 1.89867e-24),
    19: (0.0, 1.28999e-08, -4.45747e-13, 5.42677e-18, -3.02494e-23),
    28: (0.0, 5.35059e-08, 1.32973e-12, 7.50691e-17, 6.29454e-21),
    34: (0.0, 8.87048e-08, 1.17209e-12, -4.16125e-17, -3.8253e-21),
    41: (0.0, -1.13856e-07, -5.16355e-12, -2.21902e-16, -9.28183e-21),
    46: (0.0, -8.2428e-08, 9.98838e-12, -4.26713e-16, 1.70015e-21),
    50: (0.0, 1.59085e-07, -4.78787e-12, 1.66305e-15, -8.24509e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (567.00647, 29.774149, 1.56),  # 1
    (-305.96356, 215.805682, None),
    (-375.35826, -185.805682, "mirror"),
    (-1771.14235, 215.805682, "mirror"),
    (1046.06672, 43.621058, 1.56),  # 5
    (-403.21536, 1.0, None),
    (421.6951, 45.55819, 1.56),
    (-640.00612, 490.635779, None),
    (-305.40131, 10.0, 1.56),
    (-663.42492, 1.0, None),  # 10
    (-681.00059, -1.0, "mirror"),
    (-663.42492, -10.0, 1.56),
    (-305.40131, -433.3528, None),
    (163.68529, -12.344063, 1.56),
    (526.44415, -14.938916, None),  # 15
    (294.23457, 14.938916, "mirror"),
    (526.44415, 12.344063, 1.56),
    (163.68529, 474.3528, None),
    (-742.11875, 26.894368, 1.56),
    (-266.21012, 1.0, None),  # 20
    (-400.0, 15.0, 1.56),
    (-534.63536, 1.0, None),
    (184.35678, 20.0, 1.56),
    (153.88212, 10.0, None),
    (168.881, 50.0, 1.56),  # 25
    (-1758.10942, 10.0, None),
    (235.07511, 20.0, 1.56),
    (189.46638, 163.801245, None),
    (-2896.25856, 20.0, 1.56),
    (124.658, 29.898504, None),  # 30
    (-242.21131, 17.005799, 1.56),
    (-357.22247, 1.0, None),
    (192.53113, 25.0, 1.56),
    (412.29894, 8.987693, None),
    (152.52351, 53.177839, 1.56),  # 35
    (-296.92089, 10.0, None),
    (-316.87875, 15.0, 1.56),
    (-219.63445, 3.105791, None),
    (-194.61097, 20.0, 1.56),
    (-271.06241, 20.333056, None),  # 40
    (-523.95508, 16.0, 1.56),
    (-1588.24429, 1.0, None),
    (255.6107, 18.833104, 1.56),
    (1097.97464, 5.0, None),
    (151.1479, 42.445707, 1.56),  # 45
    (-331.45182, 8.725261, None),
    (-170.85207, 15.0, 1.56),
    (-227.87568, 1.0, None),
    (112.98983, 21.658527, 1.56),
    (277.63494, 1.0, None),  # 50
    (85.928, 24.591365, 1.56),
    (235.86682, 4.0, None),
    (137.24923, 31.502456, 1.56),
    (1707.9536, 6.0, None),  # 54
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
