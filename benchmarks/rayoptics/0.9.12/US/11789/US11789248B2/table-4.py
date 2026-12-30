"""Zoom lens, 18 elements, 12.4019 to 48.4945 mm, f/4.1035 to 4.109. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # entrance pupil diameter, from F/10, not given, object distance, d2, d11, d27, d29
    1: (1.24017, 1e10, 1.0113, 41.5282, 2.2958, 4.6503),
    2: (2.39979, 1e10, 16.3446, 14.7448, 3.1451, 13.948),
    3: (4.84939, 1e10, 33.9572, 1.8, 2.303, 35.1102),
    4: (1.22539, 263.0, 1.0118, 41.5282, 2.593, 4.3531),
    5: (2.33466, 269.3034, 16.3446, 14.7448, 3.8534, 13.2397),
    6: (4.64349, 244.3155, 33.9572, 1.8, 3.7792, 33.634),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 2.03159e-05, -2.39919e-08, 7.97194e-11, 3.47173e-13, 6.46836e-18),
    6: (-2.0162, 1.88379e-05, 1.139e-08, -7.93994e-10, 5.97517e-12, -1.50433e-14),
    13: (-0.469, -8.62573e-06, -3.36271e-08, 2.57615e-10, -2.86313e-12, 1.06641e-14),
    26: (-1.948, 6.93843e-06, -3.58398e-08, -1.52748e-09, 4.49958e-12, 2.74031e-13),
    27: (-0.108, 4.30106e-06, 2.14973e-08, -5.45269e-09, 5.18311e-11, 0.0),
}  # fmt: skip


def rows(d2, d11, d27, d29):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (58.0348, 5.5629, 1.6968),  # 1
        (159.1627, d2, None),
        (117.9825, 1.5, 1.90043),
        (16.0, 6.3446, None),
        (132.0846, 1.5, 1.72903),  # 5
        (23.9921, 4.7084, None),
        (-69.3348, 6.3799, 1.6727),
        (-15.8218, 1.1, 1.883),
        (-110.3309, 0.2, None),
        (77.9296, 4.9637, 1.738),  # 10
        (-40.9345, d11, None),
        (0.0, 1.2, None),
        (18.6945, 0.15, 1.5361),
        (19.4342, 4.2435, 1.7432),
        (7385.2784, 0.3382, None),  # 15
        (48.3712, 0.8, 1.48749),
        (20.3795, 3.0, None),
        (34.7731, 1.0, 1.90366),
        (11.5994, 5.3297, 1.618),
        (-108.4899, 1.0, None),  # 20
        (522.6466, 0.8, 1.85478),
        (16.0246, 2.8783, 1.92286),
        (50.2088, 1.0372, None),
        (52.8829, 0.8, 1.8707),
        (20.8928, 0.2, None),  # 25
        (14.8942, 4.559, 1.4971),
        (-21.5411, d27, None),
        (68.085, 0.8, 1.883),
        (18.7473, d29, None),
        (271.6266, 3.8186, 1.92119),  # 30
        (-46.5626, 0.2, None),
        (-75.8071, 1.1, 1.883),
        (0.0, 14.0, None),
        (0.0, 2.0, 1.5168),
        (0.0, 1.0, None),  # 35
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
lens = build(table, epd=epd, angle=51.7764)
out["ih_1"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=30.4189)
out["ih_2"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=16.2511)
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
