"""Zoom lens, 10 elements, 6.99897 to 56.00002 mm, f/3.1 to 5.0423. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # entrance pupil diameter, d3, d10, d16, d18
    1: (2.25773, 0.59976, 31.33058, 7.69341, 4.51433),
    2: (5.21344, 10.08933, 8.25005, 5.84941, 10.90817),
    3: (11.106, 22.11095, 1.59, 21.8435, 3.27745),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-0.0535, 3.4485e-05, -3.6491e-08, 0.0),
    7: (-0.1837, -6.5454e-06, 4.1099e-06, 0.0),
    8: (8.5769, 6.0909e-05, 5.5779e-07, 0.0),
    12: (-0.689, 0.00010899, 1.6473e-05, 3.5467e-07),
    13: (0.0, 0.00019328, 1.901e-05, 4.8815e-07),
    17: (0.0, -1.2785e-05, 6.0991e-07, -2.5404e-09),
}  # fmt: skip


def rows(d3, d10, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (26.839, 0.6, 1.84666),  # 1
        (16.3344, 3.8, 1.72),
        (251.214, d3, None),
        (79.0802, 0.8, 1.883),
        (10.4013, 3.9, None),  # 5
        (-15.6402, 0.5, 1.63494),
        (-11.2194, 0.8, 1.83481),
        (20840.0, 0.2, None),
        (29.3362, 2.0, 1.8081),
        (-42.8587, d10, None),  # 10
        (0.0, 0.4, None),
        (12.5777, 1.8, 1.6935),
        (-87.4358, 0.2, None),
        (5.3985, 2.4, 1.497),
        (9.5055, 0.8, 1.84666),  # 15
        (4.5362, d16, None),
        (14.1406, 1.6, 1.6935),
        (39.9405, d18, None),
        (0.0, 0.901, 1.54771),
        (0.0, 0.53, None),  # 20
        (0.0, 0.53, 1.51633),
        (0.0, 1.3601, None),  # 22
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
lens = build(table, epd=epd, angle=31.7)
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
