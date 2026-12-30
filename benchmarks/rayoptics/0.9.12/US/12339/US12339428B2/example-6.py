"""Zoom lens, 20 elements, 24.72 to 194 mm, f/4.12 to 6.5. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d13, d21, d29, d32, d36
    1: (5.99999, 1.5, 17.6358, 12.53679, 6.27123, 9.72366, 9.657663),
    2: (8.92856, 15.59832, 9.34111, 5.46459, 7.05298, 16.01381, 18.049371),
    3: (17.7419, 37.20427, 2.8714, 2.24074, 10.12752, 16.16341, 28.647187),
    4: (29.846, 54.26539, 1.75361, 1.47831, 2.5, 24.55336, 39.97149),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.9558, -4.0152e-06, 2.02052e-08, -1.03759e-10, 3.37776e-13),
    13: (0.0, -6.36415e-06, 2.72142e-08, -2.64695e-10, 8.53046e-13),
    22: (0.0, -4.72982e-06, 7.21651e-09, -1.20147e-10, 3.75555e-13),
    29: (0.0, 1.53597e-05, -6.12529e-09, 2.59e-10, -2.05818e-12),
    32: (0.0, -5.88848e-06, 4.28279e-08, -4.85291e-10, 2.28998e-12),
}  # fmt: skip


def rows(d5, d13, d21, d29, d32, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (152.2083, 2.0, 1.84666),  # 1
        (89.2068, 6.1884, 1.49782),
        (-413.2934, 0.1, None),
        (63.322, 4.883, 1.59319),
        (253.023, d5, None),  # 5
        (137.9264, 1.25, 1.882996),
        (17.8991, 4.7805, None),
        (-47.3363, 1.1, 1.897432),
        (75.2485, 0.1, None),
        (39.7397, 4.1374, 1.91885),  # 10
        (-39.0575, 0.7197, None),
        (-24.5868, 1.1, 1.802013),
        (-591.6627, d13, None),
        (0.0, 0.7464, None),
        (46.9722, 2.7552, 1.7685),  # 15
        (-93.2395, 0.5, None),
        (51.8617, 1.1, 1.987022),
        (25.2907, 2.9021, 1.623046),
        (-73.0708, 1.4973, None),
        (-29.7887, 1.0273, 1.902641),  # 20
        (-85.6917, d21, None),
        (28.7123, 3.819, 1.768369),
        (-400.5317, 2.31, None),
        (68.0478, 1.0008, 1.953752),
        (17.9627, 5.968, 1.495797),  # 25
        (-34.0844, 0.1, None),
        (42.385, 3.2656, 1.59319),
        (754.0925, 1.25, 1.790885),
        (73.7905, d29, None),
        (256.5317, 3.3327, 1.80809),  # 30
        (-33.6869, 1.0, 1.839964),
        (28.624, d32, None),
        (-20.9675, 1.25, 1.663819),
        (-40.3074, 0.1, None),
        (173.3096, 4.5044, 1.841022),  # 35
        (-72.461, d36, None),  # 36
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
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=42.6796)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
