"""Miniature camera lens, 7 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.13891, 0.00024405, -8.3909e-06, -7.839e-07, 5.9638e-08, -1.9372e-09, 2.8036e-11, -1.4192e-13),
    2: (0.403, 0.00068248, -0.00023167, 2.228e-05, -2.1171e-06, 9.1365e-08, -2.8794e-09, -2.4869e-10),
    3: (-0.68451, -0.0061203, 0.0012617, -0.00015438, 1.119e-05, 0.0, 0.0, 0.0),
    4: (-0.90903, 0.004406, 0.0028437, 0.00085461, -6.0812e-05, 0.0, 0.0, 0.0),
    5: (18.694, -0.0098044, 0.026331, 0.0022363, -0.011652, 0.0034065, 0.0, 0.0),
    6: (-10.19, 0.019516, 0.045943, -0.018903, -0.0061007, 0.0032519, 0.0, 0.0),
    7: (89.784, 0.048235, -0.0080865, -0.017307, 0.0079245, 0.0, 0.0, 0.0),
    8: (39.76, -0.13338, 0.073214, -0.036081, 0.0085136, 0.0, 0.0, 0.0),
    10: (-3.0612, -0.048184, 0.017425, -0.008777, 0.0028522, 0.0, 0.0, 0.0),
    11: (-0.14302, 0.20466, -0.32922, 0.27315, -0.11257, 0.019077, 0.0, 0.0),
    12: (-4.8796, 0.15658, -0.28085, 0.22347, -0.09308, 0.015551, 0.0, 0.0),
    13: (11.07, 0.076183, -0.0068592, -0.0066164, 0.0024028, -0.00022014, 0.0, 0.0),
    14: (-11.245, -0.035255, 0.010145, -0.0015081, 0.00015376, -6.6936e-06, -5.5074e-06, 0.0),
    15: (-0.37482, -0.067814, 0.016079, -0.0038075, 0.00060734, -5.997e-05, 2.6373e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.656, 3.62, 1.544),  # 1
    (4.334, 1.688, None),
    (4.078, 1.0, 1.514),
    (1.593, 1.521, None),
    (-6.455, 0.624, 1.544),  # 5
    (-2.313, 0.097, None),
    (-11.046, 0.567, 1.53),
    (-8.651, 0.05, None),
    (0.0, 0.577, None),
    (2.567, 1.217, 1.544),  # 10
    (-1.614, 0.066, None),
    (-1.454, 0.5, 1.639),
    (-10.809, 0.544, None),
    (2.666, 1.36, 1.544),
    (2.394, 0.7, None),  # 15
    (0.0, 0.21, 1.517),
    (0.0, 0.523, None),  # 17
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
