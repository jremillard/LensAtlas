"""Zoom lens, 16 elements, 7.2003 to 13.6021 mm, f/4.05093 to 4.0508. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d6, d10, d14, d22, d24, d29
    1: (1.77744, 5.9699, 19.3861, 3.1202, 1.621, 3.5241, 15.375999),
    2: (2.44326, 5.7466, 9.6612, 2.4786, 1.5, 8.3145, 15.376901),
    3: (3.35788, 5.9541, 2.512, 1.35, 1.5, 14.4689, 15.376835),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -4.18853e-05, -7.54669e-08, -2.74114e-09, 1.97572e-11, -7.82285e-14),
    11: (0.0, 1.15782e-05, 1.00411e-06, 2.90105e-09, 0.0, 0.0),
    29: (0.0, 5.10029e-05, 4.63941e-07, -5.18498e-09, 4.22156e-11, 0.0),
}  # fmt: skip


def rows(d6, d10, d14, d22, d24, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (30.0652, 2.0, 1.8042),  # 1
        (20.0993, 6.1365, None),
        (25.333, 2.0, 1.8047),
        (15.8623, 6.742, None),
        (30.9299, 1.2, 1.8042),  # 5
        (14.2109, d6, None),
        (129.6623, 1.2, 1.5616),
        (17.5257, 1.0124, None),
        (18.3667, 3.3449, 1.83985),
        (38.3883, d10, None),  # 10
        (33.5055, 3.3869, 1.66992),
        (-7.4366, 0.7, 1.75455),
        (-47.1613, 3.2969, None),
        (0.0, d14, None),
        (209.924, 0.7, 1.84666),  # 15
        (18.0221, 2.7047, 1.54169),
        (-14.5745, 1.1821, None),
        (-8.4946, 0.8, 1.52388),
        (45.9105, 3.5321, 1.497),
        (-11.5969, 0.2, None),  # 20
        (40.1346, 2.7562, 1.497),
        (-23.3042, d22, None),
        (28.1753, 0.8, 1.8042),
        (20.4184, d24, None),
        (133.5887, 1.2881, 1.497),  # 25
        (-326.4643, 1.0, 1.7086),
        (26.6473, 0.7455, None),
        (48.4636, 2.8299, 1.525),
        (-26.3934, d29, None),  # 29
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
lens = build(table, epd=epd, angle=59.03)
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
