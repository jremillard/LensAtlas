"""Projection zoom lens with intermediate picture, 5 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 40
EPD = 0.94  # no value depends on it

POSITIONS = {  # d5, d9, d11, d15, d21, d25, d27, d51
    1: (0.5, 19.26, 33.06, 37.08, 5.12, 33.71, 32.89, 2.879),
    2: (14.7, 1.87, 30.91, 24.19, 40.15, 16.92, 32.89, 2.879),
    3: (27.85, 0.87, 18.38, 7.42, 69.51, 4.7, 32.89, 2.879),
    4: (30.82, 0.5, 15.41, 1.03, 78.36, 2.6, 32.89, 2.879),
}


def rows(d5, d9, d11, d15, d21, d25, d27, d51):
    """Surfaces 1 to 51: radius (0 is flat), thickness, index."""
    return [
        (93.1699, 2.4999, 1.84666),  # 1
        (66.4309, 12.9333, 1.618),
        (366.5715, 0.1999, None),
        (56.7694, 6.3466, 1.83481),
        (99.917, d5, None),  # 5
        (63.347, 1.501, 1.8707),
        (23.5152, 11.8007, None),
        (-117.904, 1.1999, 1.85025),
        (47.3758, d9, None),
        (34.2404, 3.3753, 1.48749),  # 10
        (49.1304, d11, None),
        (-47.7528, 6.1185, 1.804),
        (-778.8736, 0.2007, None),
        (192.0246, 6.8095, 1.89286),
        (-50.7325, d15, None),  # 15
        (79.9392, 10.2229, 1.497),
        (-37.6297, 1.8523, 1.78472),
        (-74.2162, 7.8131, None),
        (66.0652, 8.9757, 1.7888),
        (29.3069, 7.7766, 1.497),  # 20
        (-433.2158, d21, None),
        (-35.505, 7.9047, 1.84666),
        (-74.1632, 0.1997, None),
        (-467.2417, 5.7909, 1.52841),
        (-42.2601, d25, None),  # 25
        (36.3002, 5.3705, 1.7725),
        (90.6185, d27, None),
        (-26.7971, 7.0, 1.80518),
        (297.4055, 4.805, None),
        (-43.7157, 12.4523, 1.8061),  # 30
        (-28.9226, 0.5511, None),
        (130.7837, 6.0629, 1.72916),
        (-110.6957, 16.3613, None),
        (31.5412, 8.3147, 1.497),
        (-198.4366, 0.2002, None),  # 35
        (28.3485, 5.2879, 1.72916),
        (153.0078, 1.1028, None),
        (-664.422, 6.0572, 1.62004),
        (12.5753, 13.963, None),
        (0.0, 2.8599, None),  # 40
        (-13.812, 2.8055, 1.84666),
        (-1266.5385, 0.6142, None),
        (-70.6525, 4.0319, 1.59522),
        (-18.9753, 0.2, None),
        (232.5929, 5.4045, 1.618),  # 45
        (-21.9504, 27.3008, None),
        (41.5461, 4.4272, 1.8707),
        (163.3553, 12.34, None),
        (0.0, 23.0, 1.51633),
        (0.0, 3.0, 1.48749),  # 50
        (0.0, d51, None),  # 51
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
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["image_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["image_4"] = focus(lens)
print(json.dumps(out))
