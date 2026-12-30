"""Zoom lens, 20 elements, 28.8086 to 101.8857 mm, f/2.9114 to 2.9097. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # entrance pupil diameter, from F/10, not given, object distance, d5, d12, d27, d30, d35
    1: (2.8809, 1e10, 1.0, 30.498, 1.4949, 8.2462, 13.5),
    2: (4.9984, 1e10, 19.8699, 12.5471, 5.7522, 8.6536, 15.4589),
    3: (10.1889, 1e10, 48.7357, 1.3, 7.6084, 12.008, 19.6524),
    4: (2.81192, 640.0, 1.0, 30.498, 1.9137, 7.8274, 13.5),
    5: (4.67883, 632.4574, 19.8699, 12.5471, 6.8779, 7.5279, 15.4589),
    6: (8.24739, 605.4345, 48.7357, 1.3, 11.1287, 8.4877, 19.6524),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (0.0, -3.71224e-06, -7.54248e-10, -8.10446e-12, 1.58508e-14, 0.0),
    22: (8.7544, -3.73634e-06, -9.94629e-08, 2.10401e-10, 2.38821e-13, 5.85973e-16),
    23: (0.0, 2.23671e-05, -1.20692e-07, 7.69895e-11, 5.84925e-13, 0.0),
    26: (0.0, 2.26546e-05, -9.9862e-08, 2.72553e-10, -2.12889e-12, 5.61288e-15),
    27: (0.0, 1.70547e-05, -3.8496e-08, 3.62167e-10, -2.64544e-12, 6.4848e-15),
    34: (0.0, 2.24163e-06, 9.38154e-08, -2.94316e-10, 1.98794e-13, 0.0),
    35: (0.0, -1.23427e-05, 6.39381e-08, -2.28462e-10, 1.2736e-13, 0.0),
}  # fmt: skip


def rows(d5, d12, d27, d30, d35):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (297.5731, 1.5, 1.92119),  # 1
        (137.758, 7.9005, 1.59282),
        (-281.1578, 0.2, None),
        (67.1396, 5.5565, 1.59282),
        (137.62, d5, None),  # 5
        (132.8796, 1.2, 1.883),
        (23.3857, 7.6843, None),
        (-81.8769, 1.2, 1.755),
        (25.0947, 12.3276, 1.7888),
        (-45.9757, 3.0568, None),  # 10
        (-29.1025, 1.2, 1.85135),
        (-73.062, d12, None),
        (0.0, 1.2, None),
        (63.4705, 2.8962, 1.92286),
        (200.0, 0.2, None),  # 15
        (28.0309, 7.3539, 1.618),
        (170.0544, 0.3589, None),
        (43.3025, 1.2, 1.85478),
        (19.4226, 8.6987, 1.59282),
        (-68.0, 1.2, 1.90366),  # 20
        (40.448, 3.5558, None),
        (-79.5113, 1.2, 1.88202),
        (-244.9386, 0.2, None),
        (29.611, 7.1754, 1.618),
        (-50.0966, 0.2, None),  # 25
        (1444.6811, 2.5223, 1.88202),
        (-78.0022, d27, None),
        (222.419, 3.0223, 1.92119),
        (-48.0792, 0.9, 1.788),
        (22.7893, d30, None),  # 30
        (51.41, 1.5, 1.90366),
        (21.4867, 8.6463, 1.60562),
        (-50.6655, 6.4054, None),
        (-24.4947, 1.5, 1.6935),
        (-62.5408, d35, None),  # 35
        (0.0, 2.5, 1.5168),
        (0.0, 1.0, None),  # 37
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
lens = build(table, epd=epd, angle=38.422)
out["ih_1"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=22.4917)
out["ih_2"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=11.4289)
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
