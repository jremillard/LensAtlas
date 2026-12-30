"""Zoom lens, 20 elements, 14.4195 to 145.4801 mm, f/3.60057 to 5.80043. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # entrance pupil diameter, d5, d11, d16, d28, d31, d37, d39
    1: (4.00478, 1.0, 3.7603, 15.1769, 2.0675, 5.0503, 11.1733, 1.006625),
    2: (10.9219, 30.693, 2.8658, 4.8771, 7.3071, 2.6335, 19.9562, 1.074252),
    3: (25.0809, 56.5691, 2.0, 1.5, 1.0, 15.6147, 25.4605, 0.979927),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -1.55711e-05, 5.12022e-08, -2.29523e-09, 1.12839e-11),
    16: (0.0, -1.0223e-05, 2.34863e-08, -1.21507e-09, 2.211e-11),
    26: (0.0, -6.08663e-05, -1.02979e-07, -1.95916e-10, 6.5758e-12),
    31: (0.0, -1.2076e-05, -2.6394e-07, 7.32088e-09, -8.30305e-11),
}  # fmt: skip


def rows(d5, d11, d16, d28, d31, d37, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (82.856, 1.2, 1.84666),  # 1
        (61.4856, 9.1346, 1.497),
        (-2787.8086, 0.2, None),
        (49.4387, 6.7199, 1.497),
        (110.7675, d5, None),  # 5
        (30.9552, 0.8, 1.88267),
        (10.9851, 5.7037, None),
        (-62.0201, 1.2, 1.85976),
        (42.2707, 0.1029, None),
        (20.416, 2.8085, 1.92286),  # 10
        (126.2621, d11, None),
        (-79.8788, 1.5284, 1.92286),
        (-30.9344, 0.5947, None),
        (-18.9813, 0.8, 1.88287),
        (44.9467, 1.3513, 1.92286),  # 15
        (138.8162, d16, None),
        (0.0, 1.5, None),
        (26.1995, 1.9862, 1.81231),
        (-980.8296, 0.1, None),
        (24.8186, 2.0517, 1.66588),  # 20
        (-869.2879, 2.5932, None),
        (-45.8069, 0.8, 1.92286),
        (46.3111, 0.1, None),
        (30.6021, 2.114, 1.497),
        (-54.3723, 2.9537, None),  # 25
        (54.725, 0.8, 1.74728),
        (31.3323, 2.3599, 1.5665),
        (-26.9919, d28, None),
        (-56.6387, 1.3367, 1.84666),
        (-28.8526, 0.8, 1.81159),  # 30
        (109.7497, d31, None),
        (77.5399, 2.0869, 1.62538),
        (-38.553, 0.8975, None),
        (-17.3364, 0.8, 1.88289),
        (-68.3179, 0.1, None),  # 35
        (41.6317, 1.6549, 1.65233),
        (214.4634, d37, None),
        (0.0, 4.2, 1.5168),
        (0.0, d39, None),  # 39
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
lens = build(table, epd=epd, angle=40.4346)
out["ih"] = chief_ray_height(lens)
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
