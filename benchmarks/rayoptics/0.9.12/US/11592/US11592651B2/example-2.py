"""Zoom lens, 13 elements, 14.43 to 29.11 mm, f/4.1. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d8, d14, d21, d23, d25
    1: (3.51951, 28.929, 12.659, 2.011, 3.914, 25.977155),
    2: (4.88049, 13.211, 11.234, 3.965, 3.385, 31.497604),
    3: (7.1, 1.599, 8.667, 6.046, 3.871, 40.267753),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, -1.19107e-05, 1.6958e-08, -1.21696e-10, 2.63314e-13, 0.0),
    4: (-1.0, 3.86364e-05, 4.04048e-08, 4.14632e-11, 1.08673e-12, -3.5092e-15),
    19: (0.0, -1.57314e-05, -5.85331e-08, -1.51543e-10, -1.9025e-12, 0.0),
    25: (-1.0, 2.59736e-05, 1.09567e-08, 4.63419e-10, -1.35618e-12, 0.0),
}  # fmt: skip


def rows(d8, d14, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (105.1205, 3.0, 1.6937),  # 1
        (14.1427, 7.068, None),
        (35.0031, 2.955, 1.76546),
        (23.3241, 7.971, None),
        (-137.4891, 1.847, 1.8042),  # 5
        (56.8521, 0.1, None),
        (33.728, 5.0, 2.001),
        (203.4535, d8, None),
        (54.1078, 3.0, 1.53768),
        (-96.4403, 0.1, None),  # 10
        (32.3353, 1.5, 1.74397),
        (13.1178, 4.0, 1.51225),
        (-480.9988, 2.0, None),
        (0.0, d14, None),
        (38.436, 2.0, 1.883),  # 15
        (15.3866, 3.5, 1.49003),
        (-200.1513, 0.0, None),
        (52.6956, 3.0, 1.55332),
        (-98.9966, 0.0, None),
        (165.5106, 3.0, 1.49782),  # 20
        (-36.8933, d21, None),
        (620.1856, 1.5, 1.883),
        (30.8035, d23, None),
        (-108.1702, 3.0, 1.48743),
        (-36.5797, d25, None),  # 25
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
lens = build(table, epd=epd, angle=57.34)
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
