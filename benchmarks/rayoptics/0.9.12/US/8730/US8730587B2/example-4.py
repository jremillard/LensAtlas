"""Zoom lens, 13 elements, 3.998 to 45.875 mm, f/1.84 to 2.86. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d12, d17, d22
    1: (2.17052, 0.7, 32.484, 16.30236, 2.73164),
    2: (6.11777, 20.57107, 12.62172, 10.74618, 8.24682),
    3: (16.0667, 31.58374, 1.60026, 5.55462, 13.47938),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00044787, 7.3678e-06, -4.4682e-08),
    9: (0.0, -0.00071046, 8.7428e-06, -1.1765e-07),
    14: (0.0, -8.2921e-05, 6.5431e-08, 0.0),
    15: (0.0, 7.9777e-05, 0.0, 0.0),
    23: (0.0, -0.00048081, 8.0925e-06, 1.095e-07),
    24: (0.0, 2.9366e-05, 5.2804e-06, 1.969e-07),
}  # fmt: skip


def rows(d5, d12, d17, d22):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (57.4312, 1.1, 1.84666),  # 1
        (34.2144, 8.9948, 1.48749),
        (642.8284, 0.15, None),
        (33.1748, 5.1517, 1.72916),
        (95.8748, d5, None),  # 5
        (400.0, 1.1, 1.72916),
        (7.0807, 4.2788, None),
        (43.0, 1.1, 1.53368),
        (17.1612, 1.6669, None),
        (-15.8946, 0.85, 1.59282),  # 10
        (265.2395, 2.2, 1.94595),
        (-29.1259, d12, None),
        (0.0, 0.7, None),
        (13.481, 3.2, 1.53368),
        (-18.6665, 0.15, None),  # 15
        (181.9738, 0.7, 1.84666),
        (20.3665, d17, None),
        (20.6599, 3.4, 1.72342),
        (-33.9741, 0.15, None),
        (16.2761, 3.8, 1.58313),  # 20
        (-16.2761, 0.7, 1.80518),
        (15.819, d22, None),
        (-100.0, 1.6, 1.53368),
        (-13.807, 2.7, None),
        (0.0, 1.0, 1.51633),  # 25
        (0.0, 0.3, None),
        (0.0, 0.7, 1.51633),
        (0.0, 0.5309, None),  # 28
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
lens = build(table, epd=epd, angle=38.5)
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
