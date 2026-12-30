"""Zoom lens, 6 elements, 8.12 to 23.39 mm, f/2.89 to 5.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4

POSITIONS = {  # entrance pupil diameter, d3, d8, d10, d12
    1: (2.80969, 14.93, 1.1, 2.5, 4.28),
    2: (3.15152, 11.15, 3.88, 2.2, 3.7),
    3: (3.51042, 7.91, 5.84, 3.1, 3.31),
    4: (3.91957, 4.98, 7.43, 5.23, 3.14),
    5: (4.29174, 2.73, 9.23, 7.41, 3.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-15.776, -0.000422513, 1.52534e-05, -2.58294e-07, 2.15094e-09),
    3: (62.986, -5.46325e-05, 5.22355e-07, 7.47251e-08, -2.59679e-09),
    5: (-1.375, 0.00059276, 3.29704e-06, -2.37832e-07, 0.0),
    6: (58.183, 0.000674242, 6.09294e-06, 0.0, 0.0),
    10: (0.0, -2.61727e-05, 5.69324e-06, -1.96963e-06, 6.99317e-08),
    11: (70.208, 0.0, 0.0, 0.0, 0.0),
    12: (-8.029, -0.000713654, 1.19084e-05, 1.96023e-08, -1.05869e-09),
}  # fmt: skip


def rows(d3, d8, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-14.706, 0.7, 1.58313),  # 1
        (18.885, 0.78, 1.63494),
        (49.972, d3, None),
        (0.0, 0.0, None),
        (5.032, 1.71, 1.7432),  # 5
        (-30.235, 0.3, None),
        (10.531, 1.49, 1.8081),
        (3.487, d8, None),
        (80.0, 0.8, 1.52542),
        (26.257, d10, None),  # 10
        (61.805, 2.4, 1.52542),
        (-9.6, d12, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, 0.5, None),  # 16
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
lens = build(table, epd=epd, angle=31.975)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
epd, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
