"""Zoom lens, 18 elements, 24.8 to 67.9 mm, f/3.5. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d7, d13, d26, d30, d32, d34
    1: (7.08571, 2.0, 17.679, 20.371, 4.463, 8.754, 3.289, 11.75513),
    2: (14.2857, 19.897, 14.397, 5.813, 2.867, 8.749, 13.586, 20.531108),
    3: (19.4, 29.314, 13.852, 2.0, 2.0, 8.885, 24.053, 22.231576),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.50942e-06, -6.77248e-09, 6.81523e-12, -1.86349e-15),
    20: (0.0, -2.45608e-05, -6.09341e-09, 4.2389e-11, -3.30984e-13),
    26: (0.0, -1.46127e-06, -1.78339e-08, 1.84178e-11, -1.65357e-13),
    31: (0.0, -1.14793e-07, -2.17369e-08, 6.66752e-11, -6.03155e-13),
}  # fmt: skip


def rows(d5, d7, d13, d26, d30, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (800.0, 2.5, 1.84666),  # 1
        (161.6173, 3.0, 1.59319),
        (233.4567, 0.2, None),
        (88.3647, 5.578, 1.816),
        (1494.7667, d5, None),  # 5
        (500.0, 2.0, 1.67798),
        (20.0442, d7, None),
        (-23.6909, 1.2, 1.59319),
        (-99.5585, 0.2, None),
        (130.0428, 3.826, 1.85),  # 10
        (-52.3275, 1.221, None),
        (-32.7025, 1.2, 1.603),
        (-46.7034, d13, None),
        (0.0, 1.658, None),
        (42.4477, 4.725, 1.7552),  # 15
        (-240.9219, 1.366, None),
        (27.1858, 6.996, 1.49782),
        (-51.9273, 1.3, 2.00069),
        (50.0514, 2.382, None),
        (108.1669, 2.719, 1.66755),  # 20
        (-76.2004, 0.2, None),
        (-3410.9598, 1.2, 1.85478),
        (20.2029, 7.635, 1.49782),
        (-49.1628, 1.439, None),
        (149.7679, 6.074, 1.72825),  # 25
        (-30.1914, d26, None),
        (-162.6654, 2.46, 1.94594),
        (-61.8074, 0.2, None),
        (86.8437, 2.035, 1.804),
        (28.2564, d30, None),  # 30
        (-20.2693, 1.3, 1.9515),
        (-44.8147, d32, None),
        (15425.48, 2.506, 1.84666),
        (-190.6511, d34, None),  # 34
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
lens = build(table, epd=epd, angle=42.54)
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
print(json.dumps(out))
