"""Zoom lens, 7 elements, 4.75 to 16.624 mm, f/2.88 to 5.8. RayOptics 0.9.12.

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
    1: (1.6465, 13.6977, 2.7747, 4.4073, 0.891883),
    2: (2.29003, 5.5507, 8.1782, 4.0264, 0.887092),
    3: (2.86544, 1.356, 18.3203, 2.4331, 0.892199),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.48292, 0.00200953, -3.30942e-05, 1.24549e-06, -5.4188e-08, 1.67552e-09, -1.85749e-11),
    3: (0.0, 0.0001087, -2.7907e-06, -1.43493e-07, 7.79042e-09, -1.15456e-10, 1.05334e-12),
    6: (-0.217125, -0.000275317, -4.74567e-07, -6.21732e-07, 1.78573e-08, 0.0, 0.0),
    12: (0.0, -0.000215884, -1.2625e-05, 1.61643e-07, 0.0, 0.0, 0.0),
    13: (0.0, 1.57166e-05, -4.52204e-05, 3.51251e-06, -1.85418e-07, 4.11986e-09, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (16.96803, 1.0, 2.0114),  # 1
        (5.1439, 1.983, None),
        (8.48818, 1.6, 2.14),
        (12.11534, d4, None),
        (0.0, 0.35, None),  # 5
        (4.6705, 2.1, 1.883),
        (-24.62172, 0.4, 1.80518),
        (3.94896, 0.4769, None),
        (19.35685, 0.4, 1.847),
        (17.99911, 1.1441, 1.70182),  # 10
        (-14.69344, d11, None),
        (19.7252, 1.52, 1.68863),
        (-42.18457, d13, None),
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
lens = build(table, epd=epd, angle=38.1872)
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
