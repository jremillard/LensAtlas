"""Zoom lens, 10 elements, 1.1 to 1.71 mm, f/1.79 to 1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # entrance pupil diameter, d8, d20
    1: (0.614525, 8.76, 1.2),
    2: (0.779006, 4.62, 1.75),
    3: (0.929348, 1.96, 2.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.0018e-05, 1.82712e-08, 2.35765e-13, -3.60209e-24),
    2: (0.0, -0.000129434, -8.97572e-08, 1.32305e-19, 0.0),
    10: (0.0, -0.00042244, 3.70968e-06, 8.769e-06, 0.0),
    11: (0.0, 0.000245928, 3.92513e-05, 5.47609e-07, 0.0),
    19: (0.0, -0.0012252, 7.64747e-05, -3.004e-06, 0.0),
    20: (0.0, 0.000337174, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (39.667, 1.6, 1.6935),  # 1
        (8.95, 3.06, None),
        (15.084, 2.1, 1.883),
        (4.631, 3.59, None),
        (-15.499, 4.99, 1.9591),  # 5
        (-10.449, 0.3, None),
        (-8.476, 2.57, 1.6968),
        (-226.259, d8, None),
        (0.0, 0.0, None),
        (-9.211, 2.53, 1.5533),  # 10
        (-7.092, 0.4, None),
        (8.077, 2.55, 1.804),
        (-105.426, 1.77, None),
        (7.852, 0.7, 1.9229),
        (3.361, 1.33, 1.5952),  # 15
        (9.409, 0.54, None),
        (14.364, 1.35, 1.497),
        (-10.733, 0.15, None),
        (114.942, 1.2, 1.5533),
        (-11.766, d20, None),  # 20
        (0.0, 1.4, 1.5163),
        (0.0, 0.41, None),  # 22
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
lens = build(table, epd=epd, angle=87.5)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
