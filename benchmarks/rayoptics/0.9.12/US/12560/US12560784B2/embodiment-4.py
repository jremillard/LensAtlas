"""Wide projection lens, 60.7 degrees half field, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.38  # no value depends on it

POSITIONS = {  # object distance, d2, d6, d9, d34
    1: (10900.0, 17.102, 12.818, 4.088, 15.084),
    2: (1450.0, 17.456, 14.177, 2.375, 15.084),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-11.401, 0.000234194, -1.13226e-06, 8.8726e-08, -4.0938e-09, 6.74074e-11, -1.32006e-12, 3.85785e-14, -1.78515e-16, -1.69184e-17, 3.87634e-19, -3.41106e-21, 1.1614e-23, 0.0, 0.0),
    2: (-100.0, 0.000130494, 7.91852e-06, -5.09293e-08, -2.35275e-09, -7.44043e-11, 4.30173e-12, -1.56644e-13, 4.09438e-15, -5.09345e-17, 2.11593e-19, 1.84565e-23, 2.86559e-24, 0.0, 0.0),
    19: (0.0, 0.0, -0.000101832, 0.0, 4.154e-07, 0.0, -1.02308e-09, 0.0, -1.11338e-12, 0.0, 1.48744e-14, 0.0, 5.23764e-27, 0.0, 2.02623e-30),
    20: (-11.363, 0.0, -4.16004e-05, 0.0, 2.54288e-07, 0.0, -6.07846e-10, 0.0, -9.40986e-14, 0.0, 4.1217e-15, 0.0, -5.15036e-21, 0.0, 1.96665e-30),
}  # fmt: skip


def rows(d2, d6, d9, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (-34.584, 5.0, 1.53116),  # 1
        (-68.772, d2, None),
        (55.271, 2.5, 1.83481),
        (26.388, 8.742, None),
        (64.368, 2.0, 1.83481),  # 5
        (19.757, d6, None),
        (-56.43, 1.5, 1.72916),
        (25.0, 12.0, 1.69895),
        (-51.078, d9, None),
        (-118.104, 9.0, 1.80809),  # 10
        (-19.044, 1.5, 1.98612),
        (-203.334, 4.044, None),
        (243.448, 6.345, 1.69895),
        (-33.37, 16.326, None),
        (0.0, 0.894, None),  # 15
        (-57.994, 2.0, 1.90043),
        (19.841, 10.464, 1.86966),
        (-75.115, 0.1, None),
        (330.026, 2.0, 1.58913),
        (29.237, 0.5, None),  # 20
        (25.613, 7.782, 1.72825),
        (-25.0, 1.5, 1.90043),
        (24.71, 8.825, 1.48749),
        (-29.949, 0.1, None),
        (-52.38, 1.2, 2.00069),  # 25
        (44.272, 8.6, 1.48749),
        (-27.918, 0.2, None),
        (74.624, 1.2, 2.001),
        (34.572, 8.901, 1.497),
        (-56.314, 0.2, None),  # 30
        (66.262, 11.0, 1.497),
        (-36.354, 2.0, None),
        (0.0, 39.6, 1.5168),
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
