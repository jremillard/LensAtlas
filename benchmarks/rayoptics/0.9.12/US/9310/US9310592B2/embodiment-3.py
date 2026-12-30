"""Zoom lens, 25 elements, 16 to 89.97 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 30

POSITIONS = {  # entrance pupil diameter, d18, d24, d26, d29
    1: (5.71429, 0.8, 2.47, 63.7, 11.24),
    2: (17.8643, 51.76, 5.87, 9.31, 11.27),
    3: (32.1321, 68.3, 4.97, 3.49, 1.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (13.258, 3.20378e-07, 2.73143e-10, -2.36261e-13, 8.45351e-17, -1.42141e-20),
    8: (-3.82711, 2.89625e-07, 7.90882e-11, -5.24416e-14, 2.04781e-17, -6.59106e-21),
}  # fmt: skip


def rows(d18, d24, d26, d29):
    """Surfaces 1 to 46: radius (0 is flat), thickness, index."""
    return [
        (216.287, 3.0, 1.7725),  # 1
        (39.958, 28.38, None),
        (-79.457, 2.4, 1.7725),
        (225.141, 2.65, None),
        (161.71, 7.92, 1.95906),  # 5
        (-539.12, 1.05, None),
        (192.358, 11.71, 1.60311),
        (-110.902, 5.81, None),
        (7672.24, 9.44, 1.497),
        (-102.536, 2.4, 1.84666),  # 10
        (-174.749, 0.15, None),
        (171.919, 2.2, 1.84666),
        (60.157, 13.86, 1.43875),
        (494.129, 0.15, None),
        (196.393, 6.2, 1.43387),  # 15
        (-1430.611, 0.15, None),
        (217.892, 10.62, 1.7725),
        (-110.503, d18, None),
        (156.195, 1.0, 2.001),
        (32.989, 7.04, None),  # 20
        (-76.134, 1.0, 1.72916),
        (130.038, 2.33, None),
        (61.404, 7.31, 1.78472),
        (-56.016, d24, None),
        (-43.041, 1.0, 1.83481),  # 25
        (-113.471, d26, None),
        (-46.947, 1.0, 1.72916),
        (142.105, 2.8, 1.92286),
        (-2478.248, d29, None),
        (0.0, 1.46, None),  # 30
        (-1036.033, 4.54, 1.6968),
        (-45.818, 0.15, None),
        (80.552, 7.96, 1.48749),
        (-44.216, 1.0, 2.00069),
        (-162.325, 0.15, None),  # 35
        (29.403, 4.9, 1.58913),
        (89.616, 23.68, None),
        (1339.409, 1.0, 1.883),
        (42.722, 3.25, 1.92286),
        (-81.385, 2.24, None),  # 40
        (-39.062, 1.0, 2.00069),
        (27.764, 1.78, None),
        (36.649, 5.56, 1.48749),
        (-35.62, 0.19, None),
        (37.586, 5.38, 1.48749),  # 45
        (461.019, 46.0, None),  # 46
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
lens = build(table, epd=epd, angle=42.77)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=16.48)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=9.34)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
