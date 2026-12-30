"""Miniature camera lens, 5 elements, 3.32 mm, f/3.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-8.21187, 0.410007, -0.758918, 1.27441, -1.78036, 0.298998, 0.189325, 0.0),
    2: (-8.8735e-16, -0.0850794, 0.0571827, -0.564226, 0.74142, -2.4912, 1.41639, 0.0),
    4: (-1.76278, 0.0602499, 0.337999, -0.614615, -1.87363, 5.14231, -4.51671, 0.0),
    5: (-30.0, 0.0409424, 0.260081, 0.0592628, -2.29198, 2.9154, -1.14527, 0.0),
    6: (-30.0, -0.593832, 0.972833, -4.41815, 10.5149, -9.84272, 0.0, 0.0),
    7: (-9.87308, -0.474823, 0.914061, -3.39494, 7.93534, -9.73312, 6.66143, -2.11102),
    8: (-12.7617, -0.298575, 0.392768, -1.22136, 1.57501, -0.397726, -0.169317, 0.0),
    9: (-3.91237, -0.342089, 0.423702, -0.588868, 0.426746, -0.0887733, 0.0, 0.0),
    10: (-30.0, -0.338213, 0.158602, -0.0199819, -0.0357046, 0.0254819, -0.00456303, 0.0),
    11: (-6.59885, -0.217684, 0.15707, -0.0890014, 0.0306607, -0.0060376, 0.000518027, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.32235, 0.503, 1.535),  # 1
    (-5.4986, -0.015, None),
    (0.0, 0.121, None),
    (-2.50777, 0.24, 1.65),
    (-28.9687, 0.358, None),  # 5
    (17.9297, 0.268, 1.543),
    (10.4183, 0.288, None),
    (-1.93873, 0.623, 1.535),
    (-0.79278, 0.176, None),
    (46.0111, 0.399, 1.535),  # 10
    (0.91831, 0.5, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.299, None),  # 13
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
