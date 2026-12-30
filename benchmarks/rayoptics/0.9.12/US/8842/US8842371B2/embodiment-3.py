"""Zoom lens, 27 elements, 9.3 to 930 mm, f/1.85 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27
EPD = 0.47  # no value depends on it

POSITIONS = {  # d10, d17, d26
    1: (3.07, 266.1, 3.0),
    2: (141.07, 100.56, 30.54),
    3: (176.64, 1.96, 93.57),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (-25323.4, -4.13015e-07, -2.14627e-10, 2.26588e-13),
    19: (5225.65, 8.81676e-08, 1.5818e-12, 6.14872e-15),
    25: (-9.48244, -7.57187e-07, -1.54476e-10, 2.42122e-14),
}  # fmt: skip


def rows(d10, d17, d26):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (7000.0, 6.0, 1.834),  # 1
        (345.379, 2.0, None),
        (345.379, 25.91, 1.43387),
        (-527.375, 20.74, None),
        (331.921, 18.73, 1.43387),  # 5
        (-4082.422, 0.25, None),
        (264.903, 19.29, 1.43387),
        (3887.712, 0.25, None),
        (171.964, 16.12, 1.43875),
        (367.798, d10, None),  # 10
        (1547.347, 2.0, 2.0033),
        (43.466, 8.24, None),
        (-55.129, 2.0, 1.883),
        (63.246, 9.63, 1.92286),
        (-66.171, 1.02, None),  # 15
        (-59.413, 2.0, 1.7725),
        (2736.384, d17, None),
        (108.766, 12.13, 1.56907),
        (-3543.181, 0.2, None),
        (100.674, 13.34, 1.497),  # 20
        (-613.181, 0.2, None),
        (103.7, 2.5, 1.84666),
        (60.132, 20.33, 1.43875),
        (-268.844, 0.2, None),
        (201.189, 5.73, 1.43875),  # 25
        (-889.802, d26, None),
        (0.0, 6.5, None),
        (211.142, 1.0, 1.883),
        (28.49, 0.19, None),
        (25.313, 5.25, 1.7847),  # 30
        (126.175, 4.75, None),
        (-58.883, 1.0, 1.883),
        (907.627, 5.87, None),
        (-25.41, 1.2, 1.816),
        (38.551, 3.56, 1.71736),  # 35
        (-774.755, 3.03, None),
        (-53.48, 10.54, 1.6393),
        (-24.309, 6.41, None),
        (79.464, 4.0, 1.58144),
        (-334.906, 0.2, None),  # 40
        (106.018, 4.0, 1.51742),
        (-196.825, 1.0, None),
        (-125.253, 1.6, 1.83481),
        (26.494, 7.83, 1.497),
        (-542.191, 0.2, None),  # 45
        (79.746, 8.85, 1.51633),
        (-25.971, 1.6, 1.883),
        (-75.619, 0.2, None),
        (214.975, 7.42, 1.48749),
        (-33.382, 14.0, None),  # 50
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 12.0, None),  # 53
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
