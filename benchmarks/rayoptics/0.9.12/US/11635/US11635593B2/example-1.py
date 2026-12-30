"""Wide-angle lens, 6 elements, 1.52 mm, f/2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.076  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.352228, -0.457367, 0.554815, -0.443051, 0.208686, -0.044677, 0.0),
    2: (0.0, 0.482462, -0.27532, -0.431932, 2.93776, -4.36257, 1.91316, 0.0),
    3: (0.0, -0.201547, -0.0814268, -1.28672, 4.77938, -3.65505, 0.0, 0.0),
    4: (0.0, -0.0740746, -0.199421, 0.306977, 11.7718, -13.3441, 0.0, 0.0),
    5: (-4.823, -0.0112792, 0.840112, -18.5087, 142.801, -559.146, 785.652, 0.0),
    6: (6.408, -0.728042, 1.7029, -5.51765, -0.727612, 33.3137, -60.2001, 0.0),
    7: (0.0, -1.32354, 2.41577, -11.1894, 36.398, -83.0887, 72.6161, 0.0),
    8: (-30.94, -0.373681, 0.142649, 0.840185, -2.19014, 1.94169, -0.569101, 0.0),
    9: (99.0, 0.0666785, -0.461831, 1.39346, -1.95226, 1.36069, -0.365587, 0.0),
    10: (-0.7458, 0.86666, -2.11698, 4.36311, -5.36845, 3.62156, -0.962811, 0.0),
    11: (0.0, -0.514975, 0.0676306, 0.397418, -0.582852, 0.326641, -0.0741583, 0.00443995),
    12: (-4.282, -0.280838, 0.231316, -0.134749, 0.0435661, -0.00666171, 8.48645e-05, 6.50383e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.784, 0.277, 1.544),  # 1
    (1.089, 0.48, None),
    (1.428, 0.288, 1.661),
    (1.689, 0.127, None),
    (2.423, 0.489, 1.544),  # 5
    (-1.779, 0.119, None),
    (4.929, 0.24, 1.661),
    (2.246, 0.135, None),
    (-10.002, 0.76, 1.544),
    (-0.651, 0.076, None),  # 10
    (1.513, 0.34, 1.639),
    (0.607, 0.306, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.624, None),  # 14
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
