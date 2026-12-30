"""Zoom lens, 20 elements, 72.1 to 194 mm, f/2.91 to 2.92. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d7, d10, d12, d26, d30, d32, d38
    1: (24.7766, 2.0, 12.9395, 41.0706, 31.1131, 8.6126, 11.4375, 4.8173, 1.001608),
    2: (40.9722, 37.2532, 13.3049, 14.4825, 22.0825, 7.3749, 10.2207, 7.272, 1.001642),
    3: (66.4384, 74.449, 7.0327, 1.7781, 3.8635, 3.0, 18.8143, 3.0531, 1.001908),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    14: (0.0, -1.92978e-06, -1.13041e-09, -4.14285e-12, 2.70122e-15, 0.0, 0.0, 0.0, 0.0, 0.0),
    21: (0.0, -2.30167e-06, 1.60528e-08, -2.79593e-10, 3.56333e-12, -2.99479e-14, 1.59267e-16, -5.13117e-19, 9.08562e-22, -6.73031e-25),
    25: (4.96457, -7.33469e-06, 3.73637e-09, -2.02728e-11, 3.96198e-14, -3.21454e-17, 0.0, 0.0, 0.0, 0.0),
    26: (0.16956, 9.3356e-07, 3.87233e-11, -5.76068e-12, 1.59399e-14, -1.13648e-17, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d7, d10, d12, d26, d30, d32, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (201.806, 2.0, 1.7859),  # 1
        (105.8912, 7.9804, 1.437),
        (-1011.6555, 0.15, None),
        (85.6799, 7.8992, 1.437),
        (1429.1643, d5, None),  # 5
        (76.2392, 1.5, 1.437),
        (39.5071, d7, None),
        (-106.8615, 1.1, 1.55032),
        (46.3999, 2.0369, 1.85883),
        (64.7231, d10, None),  # 10
        (47.2558, 2.4919, 1.8707),
        (79.3262, d12, None),
        (0.0, 1.2, None),
        (56.7887, 2.3947, 1.8061),
        (69.4898, 0.15, None),  # 15
        (42.6395, 1.05, 1.8061),
        (27.2874, 7.2299, 1.437),
        (-2147.7312, 2.4306, None),
        (-96.8389, 2.0192, 1.80809),
        (-58.8663, 1.69, 1.6935),  # 20
        (68.4326, 1.0, None),
        (43.5305, 7.7797, 1.437),
        (-46.155, 1.05, 1.85451),
        (-1917.4093, 0.15, None),
        (66.4693, 6.3689, 1.7645),  # 25
        (-52.4075, d26, None),
        (-338.861, 1.9804, 1.86966),
        (-86.9582, 0.15, None),
        (1077.5821, 0.8, 1.755),
        (32.0123, d30, None),  # 30
        (58.1923, 5.789, 1.651),
        (-72.1469, d32, None),
        (-407.3581, 1.0, 1.437),
        (46.2549, 6.7685, None),
        (-31.6244, 1.0, 1.497),  # 35
        (-120.0951, 29.35, None),
        (0.0, 2.5, 1.5168),
        (0.0, d38, None),  # 38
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
lens = build(table, epd=epd, angle=16.44)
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
