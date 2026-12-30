"""Zoom projection lens, 25 elements, -5.456 to --5.4564 to -5.8522 mm, f/-1.99434 to -1.9953, f/-1.99 to -2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 39
DISTANCE = 1080.0  # of the object

POSITIONS = {  # entrance pupil diameter, d30, d36, d45, d51, d53
    1: (2.73594, 99.231, 2.0, 3.0203, 16.3775, 1.717018),
    2: (2.82508, 93.631, 7.5993, 2.5971, 16.8007, 1.725727),
    3: (2.93299, 86.77, 14.4608, 2.0015, 17.3963, 1.736221),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 1.11435e-06, -7.88133e-08, 1.01302e-10, -2.0807e-13, 1.70553e-16),
    8: (-0.823517, -6.99068e-06, -1.16346e-07, -1.77485e-10, 5.45776e-13, 6.78228e-16),
    17: (0.0, 4.33622e-07, 1.3473e-08, -2.16335e-10, 8.32418e-13, -8.36858e-16),
    18: (0.0, 1.01805e-05, 1.3646e-08, 7.78007e-11, -3.76506e-13, 1.01333e-15),
}  # fmt: skip


def rows(d30, d36, d45, d51, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (78.6538, 4.5, 1.84666),  # 1
        (44.6685, 10.8177, None),
        (67.016, 8.5708, 1.85883),
        (120.3583, 0.2, None),
        (52.7986, 2.5, 1.87071),  # 5
        (24.314, 7.3702, None),
        (24.001, 2.6, 1.5856),
        (12.3294, 12.026, None),
        (76.122, 3.9168, 1.5168),
        (-227.2632, 6.1148, None),  # 10
        (-134.8257, 2.722, 1.61997),
        (-42.1898, 1.3227, None),
        (109.1431, 8.1764, 1.437),
        (-21.6785, 1.839, None),
        (-25.2267, 1.5, 1.86966),  # 15
        (853.4676, 3.9166, None),
        (-43.3854, 6.9617, 1.80755),
        (-21.4534, 2.218, None),
        (-5983.6647, 13.7133, 1.497),
        (-39.9489, 7.636, None),  # 20
        (86.821, 8.6895, 1.92286),
        (1596.6287, 0.787, None),
        (38.2264, 13.7418, 1.92286),
        (80.9115, 14.833, None),
        (-256.5464, 5.0, 1.80809),  # 25
        (38.457, 9.9849, None),
        (-41.5882, 10.0, 1.77047),
        (150.7909, 20.37, None),
        (-134.9079, 12.0824, 1.85451),
        (-44.8464, d30, None),  # 30
        (190.0361, 6.0806, 1.7725),
        (-190.0361, 45.445, None),
        (-58.6473, 1.5, 1.5927),
        (58.6473, 2.9007, None),
        (67.7041, 7.9864, 1.497),  # 35
        (-48.0686, d36, None),
        (30.1424, 6.1292, 1.673),
        (75.7627, 1.9064, None),
        (0.0, 0.2, None),
        (38.9179, 1.5, 1.5168),  # 40
        (19.5361, 28.193, None),
        (-25.0906, 1.5, 1.738),
        (-278.3941, 1.0915, None),
        (302.0051, 7.9857, 1.437),
        (-29.1494, d45, None),  # 45
        (68.5074, 7.8785, 1.497),
        (-68.5074, 1.3135, None),
        (63.7683, 1.8, 1.738),
        (31.8794, 3.1619, None),
        (37.1987, 10.088, 1.437),  # 50
        (-79.3386, d51, None),
        (0.0, 31.9, 1.5168),
        (0.0, d53, None),  # 53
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
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
lens = build(table, epd=epd, distance=DISTANCE)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=67.2323)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
lens = build(table, epd=epd, distance=DISTANCE)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, distance=DISTANCE)
out["bf_3"] = focus(lens)
print(json.dumps(out))
