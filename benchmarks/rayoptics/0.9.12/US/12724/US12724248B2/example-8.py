"""Zoom lens, 20 elements, 72.1 to 193.99 mm, f/2.9 to 2.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7, d10, d12, d26, d30, d32, d38
    1: (2.0, 15.6405, 41.487, 22.2966, 9.0992, 11.8887, 6.3974, 1.001696),
    2: (37.5477, 10.2684, 18.2771, 15.3311, 7.6354, 12.2998, 7.45, 1.001797),
    3: (68.9276, 7.6702, 1.0, 3.8261, 3.0, 21.3855, 3.0, 1.002032),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    14: (0.0, -1.28686e-06, -6.05676e-10, -1.72136e-12, 1.07979e-15, 0.0, 0.0, 0.0, 0.0, 0.0),
    21: (0.0, -1.93034e-06, 1.18261e-08, -2.32683e-10, 3.09902e-12, -2.61886e-14, 1.3815e-16, -4.39942e-19, 7.70257e-22, -5.65074e-25),
    25: (6.01468, -6.39459e-06, 3.05255e-11, 4.34344e-12, -3.5904e-14, 5.26422e-17, 0.0, 0.0, 0.0, 0.0),
    26: (0.14258, 4.38571e-07, -2.00438e-09, 9.00048e-12, -3.37262e-14, 4.21672e-17, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d7, d10, d12, d26, d30, d32, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (161.2612, 2.0, 1.7859),  # 1
        (88.8085, 8.0238, 1.437),
        (-18769.295, 0.15, None),
        (90.3783, 8.0957, 1.437),
        (-1382.997, d5, None),  # 5
        (144.5996, 1.5, 1.437),
        (40.7167, d7, None),
        (-80.071, 1.1, 1.55032),
        (59.5137, 2.3391, 1.85883),
        (111.7779, d10, None),  # 10
        (50.2236, 2.6621, 1.8707),
        (90.2415, d12, None),
        (0.0, 1.2, None),
        (54.3696, 2.9919, 1.8061),
        (85.914, 0.8206, None),  # 15
        (50.1227, 1.05, 1.8061),
        (27.3537, 7.4203, 1.437),
        (2122.4422, 2.5195, None),
        (-100.225, 2.3021, 1.80809),
        (-53.3746, 1.69, 1.6935),  # 20
        (65.5912, 1.0, None),
        (44.0378, 8.2424, 1.437),
        (-41.2416, 1.05, 1.85451),
        (6098.2869, 0.15, None),
        (74.3614, 5.9569, 1.7645),  # 25
        (-59.1317, d26, None),
        (-211.1878, 2.0479, 1.86966),
        (-76.881, 0.15, None),
        (116.3444, 0.8, 1.755),
        (32.4277, d30, None),  # 30
        (49.8961, 5.8423, 1.651),
        (-105.7753, d32, None),
        (-145.3165, 1.0, 1.437),
        (45.562, 6.4429, None),
        (-38.9684, 1.0, 1.497),  # 35
        (-150.5758, 30.1431, None),
        (0.0, 2.5, 1.5168),
        (0.0, d38, None),  # 38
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
