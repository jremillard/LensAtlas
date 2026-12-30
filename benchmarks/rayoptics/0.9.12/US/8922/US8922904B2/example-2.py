"""Zoom lens, 17 elements, 18.388 to 248.238 mm, f/3.6 to 6.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.92  # no value depends on it

POSITIONS = {  # d5, d13, d23, d28, d32, d34
    1: (0.9, 43.622, 10.401, 3.77, 33.109, 2.00185),
    2: (34.251, 17.798, 5.906, 5.315, 60.979, 2.00389),
    3: (61.985, 3.965, 3.496, 1.7, 85.617, 2.00689),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    20: (0.0, -6.214685e-06, 1.178008e-05, -5.734545e-07, 2.988894e-08, 2.617898e-09, -9.134118e-11, -1.920589e-11, 3.923019e-13, -7.929852e-15, -6.308512e-16, -5.271484e-17, -2.605892e-18, 1.62277e-18, 3.760341e-19),
    21: (0.0, 1.210237e-06, -2.059917e-07, -7.148778e-09, 1.380535e-10, 2.608762e-11, 1.435216e-13, -3.19244e-13, -5.843137e-14, -7.084585e-15, -6.646965e-16, -4.473916e-17, -6.306065e-19, 4.76709e-19, 1.155446e-19),
    24: (0.0, 2.670345e-05, -1.699876e-05, -2.869234e-07, 1.883256e-07, -2.502808e-08, 1.23742e-09, -6.986446e-13, -1.406596e-12, -2.653633e-15, -2.176749e-16, -2.11695e-17, -2.497013e-18, -2.199383e-19, -2.569275e-20),
    25: (0.0, 1.41896e-05, 3.117539e-07, 2.819776e-09, -7.772038e-10, -9.142656e-11, -6.908198e-12, -4.003267e-13, -1.48336e-14, -1.835598e-15, -2.12555e-16, -2.258551e-17, -2.231667e-18, -3.89877e-19, -4.124631e-20),
    31: (0.0, -6.078072e-06, -8.397924e-08, -3.195286e-07, -4.462125e-09, 2.561994e-09, 7.007254e-11, -2.680817e-11, 9.907504e-13, -9.622458e-15, -9.379487e-16, -8.488742e-17, -7.08019e-18, -6.276121e-19, -3.345415e-20),
    32: (0.0, 7.219238e-07, -1.310513e-07, -3.857289e-09, -5.848393e-10, -7.783658e-11, -7.925124e-12, 0.0, -5.825802e-14, 0.0, 0.0, 0.0, 0.0, -8.095367e-19, -9.331008e-20),
}  # fmt: skip


def rows(d5, d13, d23, d28, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (85.2292, 2.52, 1.84661),  # 1
        (61.7335, 9.054, 1.497),
        (-1963.5475, 0.1, None),
        (66.8404, 4.168, 1.603),
        (147.8987, d5, None),  # 5
        (88.0438, 1.4, 1.883),
        (18.3402, 8.245, None),
        (-50.9539, 1.05, 1.83481),
        (63.5833, 1.045, None),
        (37.533, 6.423, 1.84661),  # 10
        (-37.533, 0.405, None),
        (-32.602, 1.05, 1.7725),
        (97.2521, d13, None),
        (0.0, 1.0, None),
        (33.0761, 3.238, 1.54814),  # 15
        (-58.1129, 0.218, None),
        (29.9896, 4.828, 1.497),
        (-29.9896, 0.9, 1.85026),
        (200.1256, 4.148, None),
        (-64.3421, 1.5, 1.80168),  # 20
        (24.7941, 0.835, None),
        (27.9314, 2.293, 1.84661),
        (67.4658, d23, None),
        (52.0924, 4.603, 1.5153),
        (-41.794, 0.118, None),  # 25
        (48.9063, 1.05, 1.7552),
        (23.5612, 5.631, 1.48749),
        (-52.7318, d28, None),
        (-77.69, 2.362, 1.80518),
        (-34.1433, 1.323, None),  # 30
        (-38.3946, 1.5, 1.80168),
        (175.1091, d32, None),
        (0.0, 5.2, 1.5168),
        (0.0, d34, None),  # 34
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
