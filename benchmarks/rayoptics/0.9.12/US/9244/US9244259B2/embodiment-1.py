"""Zoom lens, 25 elements, 8.8 to 968 mm, f/1.8 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29
EPD = 0.44  # no value depends on it

POSITIONS = {  # d10, d17, d24, d28
    1: (2.77, 282.68, 1.18, 3.5),
    2: (98.55, 170.18, 14.74, 6.66),
    3: (183.89, 57.68, 1.56, 47.0),
    4: (199.17, 2.0, 29.89, 59.07),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (640.406, 1.93315e-07, -2.6989e-10, 1.42143e-13),
    19: (-47.9134, -1.81299e-07, 1.06331e-10, -1.59896e-14),
    25: (1.96569, -1.32891e-07, -1.24824e-11, -3.22804e-15),
}  # fmt: skip


def rows(d10, d17, d24, d28):
    """Surfaces 1 to 48: radius (0 is flat), thickness, index."""
    return [
        (6797.0, 6.0, 1.834),  # 1
        (339.38183, 1.55392, None),
        (328.64687, 25.64875, 1.43387),
        (-511.04586, 25.85381, None),
        (342.57109, 15.01615, 1.43387),  # 5
        (-11597.47237, 0.25, None),
        (244.16605, 16.15023, 1.43387),
        (1360.51151, 1.2, None),
        (206.55243, 14.0, 1.496999),
        (399.44933, d10, None),  # 10
        (1146.47021, 2.0, 1.882997),
        (45.49218, 8.19436, None),
        (-82.284, 1.9, 1.816),
        (146.27271, 3.84668, None),
        (-87.9532, 1.9, 1.834807),  # 15
        (67.79927, 6.01825, 1.95906),
        (-190.94156, d17, None),
        (199.43346, 9.10556, 1.603001),
        (-251.1911, 0.5, None),
        (199.5574, 12.04291, 1.43875),  # 20
        (-145.07467, 0.2, None),
        (111.42583, 2.5, 1.84666),
        (65.15178, 14.80454, 1.496999),
        (-6654.57563, d24, None),
        (127.25822, 3.5, 1.749505),  # 25
        (62.39948, 0.19784, None),
        (62.40201, 11.59414, 1.620411),
        (-6882.21077, d28, None),
        (0.0, 3.18904, None),
        (-93.00692, 1.8, 1.816),  # 30
        (30.97861, 5.48005, 1.808095),
        (253.25269, 6.96512, None),
        (-30.76052, 1.49977, 1.816),
        (57.34289, 9.60444, 1.548141),
        (-27.42176, 24.91827, None),  # 35
        (-215.30071, 9.39368, 1.48749),
        (-35.46337, 1.3568, None),
        (-94.43561, 3.73535, 1.834),
        (51.08404, 8.39043, 1.48749),
        (-55.61116, 0.19999, None),  # 40
        (1485.67954, 5.91933, 1.517417),
        (-29.5761, 3.99459, 1.882997),
        (-72.68917, 5.39164, None),
        (72.70044, 4.12142, 1.517417),
        (-93.96287, 10.0, None),  # 45
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 10.01262, None),  # 48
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
