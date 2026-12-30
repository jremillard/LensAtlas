"""Zoom lens, 12 elements, 22.7 to 67.9 mm, f/4.21 to 5.88. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d8, d11, d15, d17, d19, d21
    1: (5.39192, 62.024, 1.536, 2.2, 25.74, 3.523, 14.577, 14.188671),
    2: (8.96057, 9.333, 1.576, 6.706, 8.889, 29.546, 14.391, 21.346925),
    3: (11.5476, 2.263, 1.0, 19.808, 12.359, 31.736, 7.819, 26.734707),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 3.70839e-06, 7.9592e-10, 7.22303e-12, -1.14971e-14, 9.5108e-18),
    19: (0.0, 5.13891e-06, -3.95654e-09, 1.36188e-11, -1.64821e-14, 0.0),
    20: (0.0, 4.54393e-06, -1.30549e-09, 6.99274e-13, 4.7145e-15, 0.0),
}  # fmt: skip


def rows(d5, d8, d11, d15, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (260.0, 2.9, 1.74389),  # 1
        (30.1702, 13.784, None),
        (-1991.6463, 2.1, 1.59349),
        (33.7055, 8.364, 2.001),
        (89.6077, d5, None),  # 5
        (108.4958, 8.489, 1.801),
        (-30.7757, 1.5, 1.80518),
        (-204.3062, d8, None),
        (45.1018, 1.5, 1.85),
        (24.0, 9.603, 1.59319),  # 10
        (-88.4112, d11, None),
        (0.0, 1.733, None),
        (-63.2999, 1.3, 1.651),
        (36.042, 2.727, 1.90265),
        (90.4648, d15, None),  # 15
        (139.2934, 5.0, 1.48749),
        (-72.754, d17, None),
        (554.8019, 4.2, 1.58913),
        (-54.8898, d19, None),
        (-29.0077, 1.5, 1.84666),  # 20
        (-45.1973, d21, None),  # 21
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
lens = build(table, epd=epd, angle=46.34)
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
