"""Zoom lens, 7 elements, 4.75 to 16.624 mm, f/2.9 to 5.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d11, d13, d15
    1: (1.64037, 13.1785, 2.7747, 4.2234, 0.894467),
    2: (2.25803, 5.364, 8.4785, 3.8641, 0.879736),
    3: (2.7975, 1.356, 18.7823, 2.4331, 0.895189),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.60017, 0.00231962, -6.70717e-05, 2.62973e-06, -8.18318e-08, 1.83415e-09, -1.36123e-11),
    3: (0.0, 0.0001087, -1.15403e-05, 3.63218e-07, -2.68257e-09, -1.42622e-10, 6.50563e-12),
    6: (-0.22179, -0.000286349, -5.5119e-06, 2.0761e-06, -3.28456e-07, 0.0, 0.0),
    12: (0.0, 7.26731e-05, -1.1544e-05, 3.00446e-07, 0.0, 0.0, 0.0),
    13: (0.0, 0.000425659, -4.10944e-05, 2.53331e-06, -1.01328e-07, 1.92831e-09, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (28.53091, 1.0, 1.9),  # 1
        (4.88442, 1.4359, None),
        (8.12534, 1.6, 2.14),
        (14.08892, d4, None),
        (0.0, 0.35, None),  # 5
        (4.66101, 2.1, 1.883),
        (-24.62172, 0.4, 1.80518),
        (3.94896, 0.4769, None),
        (17.06923, 0.4, 1.847),
        (15.11005, 1.1441, 1.62),  # 10
        (-13.33749, d11, None),
        (17.5458, 1.52, 1.68863),
        (-32.20915, d13, None),
        (0.0, 0.78, 1.5168),
        (0.0, d15, None),  # 15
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
lens = build(table, epd=epd, angle=38.1962)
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
