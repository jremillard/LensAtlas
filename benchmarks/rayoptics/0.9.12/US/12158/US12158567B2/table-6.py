"""Zoom lens, 21 elements, 36.023 to 145.6157 mm, f/2.0602 to 2.9033. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # entrance pupil diameter, from F/10, not given, object distance, d5, d13, d28, d31, d36
    1: (3.60218, 1e10, 1.0, 34.341, 1.4985, 9.6695, 13.5),
    2: (7.49794, 1e10, 27.1468, 9.5673, 4.9803, 10.5918, 18.3273),
    3: (14.5606, 1e10, 58.8735, 1.3, 2.204, 13.287, 23.3673),
    4: (3.45813, 628.9852, 1.0, 34.341, 2.2671, 8.9009, 13.5),
    5: (6.50334, 618.3808, 27.1468, 9.5673, 7.5532, 8.0189, 18.3273),
    6: (9.96516, 589.9625, 58.8735, 1.3, 9.1951, 6.2959, 23.3673),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 2.89963e-06, -5.51989e-10, 7.77888e-12, -1.63823e-14, 2.0426e-17),
    17: (-0.1449, 5.07906e-07, 7.70271e-10, -1.64591e-14, -2.42516e-15, -1.7838e-18),
    18: (0.0, 6.18574e-06, -5.88755e-09, -6.00957e-13, 1.47022e-14, -1.55981e-17),
    27: (2.19, -5.30197e-07, -2.91735e-08, 2.10024e-10, -1.92044e-12, 2.73199e-15),
    28: (0.0, 1.12776e-05, -2.448e-08, 2.80217e-10, -2.4497e-12, 4.02006e-15),
    35: (-0.3058, -9.39037e-07, 9.78413e-08, -8.59775e-10, 2.96318e-12, -5.69564e-15),
    36: (0.0, -1.07823e-05, 4.00794e-08, -3.65098e-10, 8.64536e-13, -1.17458e-15),
}  # fmt: skip


def rows(d5, d13, d28, d31, d36):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (145.9494, 1.5, 1.91082),  # 1
        (83.3622, 9.0822, 1.497),
        (-2840.786, 0.2, None),
        (81.0894, 7.9479, 1.497),
        (1168.1206, d5, None),  # 5
        (135.289, 0.18, 1.5146),
        (86.2642, 1.5, 1.83481),
        (29.7292, 12.22, None),
        (-48.9515, 1.3, 1.55032),
        (42.1316, 6.5, 1.85025),  # 10
        (-110.1752, 4.9204, None),
        (-30.5776, 1.2, 1.755),
        (-63.4894, d13, None),
        (0.0, 1.2, None),
        (43.5524, 4.5077, 1.92286),  # 15
        (144.9998, 0.3619, None),
        (33.9965, 7.4165, 1.6935),
        (-124.7641, 0.2, None),
        (-700.0, 1.2, 1.84666),
        (21.7021, 6.9802, 1.497),  # 20
        (303.0657, 2.481, None),
        (-50.7442, 1.2, 1.90366),
        (49.9653, 4.7458, 1.497),
        (-107.3634, 0.2, None),
        (37.9205, 7.2355, 1.6393),  # 25
        (-48.1484, 0.2, None),
        (48.6112, 2.2908, 1.85135),
        (109.521, d28, None),
        (67.5033, 2.6442, 1.92286),
        (-1897.7939, 0.9, 1.83481),  # 30
        (23.7581, d31, None),
        (111.0428, 1.2, 1.90366),
        (22.3542, 8.0792, 1.6398),
        (-47.3375, 6.1126, None),
        (-22.3258, 1.8, 1.6935),  # 35
        (-59.5481, d36, None),
        (0.0, 2.5, 1.5168),
        (0.0, 1.0, None),  # 38
    ]


def build(table, epd=1.0, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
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


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
epd, distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=30.9602)
out["ih_1"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=15.3672)
out["ih_2"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=8.0607)
out["ih_3"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd, distance=distance)
out["bf_4"] = focus(lens)
epd, distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, epd=epd, distance=distance)
out["bf_5"] = focus(lens)
epd, distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, epd=epd, distance=distance)
out["bf_6"] = focus(lens)
print(json.dumps(out))
