"""Television zoom lens, 32 elements, 6.77627 to 175.6885 mm, f/1.57 to 2.307. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 42
EPD = 0.34  # no value depends on it

POSITIONS = {  # d24, d32, d41, d62
    1: (3.92565, 164.64375, 2.64629, 13.82935),
    2: (94.41169, 1.8622, 74.9418, 13.82372),
}


def rows(d24, d32, d41, d62):
    """Surfaces 1 to 62: radius (0 is flat), thickness, index."""
    return [
        (460.143, 4.3003, 1.78954),  # 1
        (118.139, 33.2986, None),
        (-360.254, 4.0999, 1.76174),
        (3535.89, 11.7409, None),
        (-245.273, 3.8, 1.77636),  # 5
        (901.852, 0.9999, None),
        (478.127, 14.3551, 1.80518),
        (-428.076, 2.668, None),
        (-404.1, 3.5999, 1.80518),
        (4664.237, 1.5796, None),  # 10
        (-2993.498, 20.6154, 1.43875),
        (-153.278, 0.1199, None),
        (6475.132, 9.4452, 1.43875),
        (-363.82, 33.4057, None),
        (278.227, 18.2691, 1.43387),  # 15
        (-397.128, 0.1205, None),
        (201.274, 3.803, 1.74574),
        (131.871, 0.9154, None),
        (135.703, 25.5423, 1.43387),
        (-656.909, 0.1213, None),  # 20
        (242.168, 14.125, 1.497),
        (-1024.907, 0.12, None),
        (122.855, 8.658, 1.497),
        (191.203, d24, None),
        (91.138, 2.0213, 1.741),  # 25
        (42.22, 8.7087, None),
        (-76.6, 2.0003, 1.713),
        (198.277, 4.2788, None),
        (-73.536, 2.0, 1.713),
        (81.946, 9.7543, 1.80518),  # 30
        (-50.636, 2.0, 1.804),
        (658.459, d32, None),
        (1825.454, 4.909, 1.43875),
        (-146.008, 0.12, None),
        (432.88, 5.5389, 1.43875),  # 35
        (-164.557, 0.1199, None),
        (172.075, 1.9999, 1.84666),
        (78.794, 10.6343, 1.497),
        (-173.082, 0.1199, None),
        (105.999, 6.9128, 1.497),  # 40
        (-397.029, d41, None),
        (0.0, 7.0449, None),
        (-61.433, 2.0, 1.72916),
        (33.519, 6.72, 1.80518),
        (-117.5, 1.8482, None),  # 45
        (-44.882, 3.8657, 1.80518),
        (-32.219, 4.7142, 1.804),
        (227.401, 3.4603, None),
        (-109.753, 13.8084, 1.717),
        (-46.463, 8.1988, None),  # 50
        (254.527, 5.3778, 1.883),
        (80.216, 0.182, None),
        (54.682, 9.1504, 1.48749),
        (-75.554, 0.4045, None),
        (116.193, 5.421, 1.80809),  # 55
        (31.498, 8.3324, 1.497),
        (-88.018, 0.1202, None),
        (65.849, 8.7226, 1.48749),
        (3898.787, 0.0, None),
        (0.0, 33.0, 1.60859),  # 60
        (0.0, 13.2, 1.51633),
        (0.0, d62, None),  # 62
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
