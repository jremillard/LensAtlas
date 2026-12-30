"""Zoom lens, 13 elements, 3.95 to 31 mm, f/1.64 to 4.3. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d3, d11, d21, d25, d27
    1: (2.40854, 0.75, 58.77, 2.29, 2.13, 3.72613),
    2: (6.37898, 38.48, 7.93, 16.19, 1.35, 3.71658),
    3: (7.2093, 34.62, 1.9, 26.45, 0.97, 3.73091),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -2.85339e-05, -1.11459e-07, 7.62958e-10, -5.61082e-12),
    14: (0.0, 4.63725e-05, -1.42645e-07, 1.52542e-09, -7.17975e-12),
    24: (0.0, -0.000123278, -7.70389e-07, 2.13878e-08, 0.0),
    25: (0.0, 0.000246643, -2.73811e-06, 4.14464e-08, 0.0),
}  # fmt: skip


def rows(d3, d11, d21, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (64.29, 2.1, 1.8),  # 1
        (43.979, 7.8, 1.804),
        (90.581, d3, None),
        (43.771, 1.1, 2.001),
        (13.355, 8.28, None),  # 5
        (-2025.1, 0.8, 1.883),
        (29.738, 5.04, None),
        (-26.155, 0.8, 1.497),
        (359.884, 0.15, None),
        (50.367, 4.0, 1.95906),  # 10
        (-140.422, d11, None),
        (0.0, 0.15, None),
        (13.834, 3.92, 1.55332),
        (-35.672, 0.15, None),
        (13.089, 0.95, 1.738),  # 15
        (8.331, 0.36, None),
        (8.414, 2.76, 1.91082),
        (11.769, 1.55, None),
        (27.387, 0.45, 2.001),
        (7.109, 3.19, 1.497),  # 20
        (-31.899, d21, None),
        (-25.535, 0.75, 1.53996),
        (10.393, 2.92, None),
        (14.732, 3.9, 1.4971),
        (-9.657, d25, None),  # 25
        (0.0, 1.2, 1.51633),
        (0.0, d27, None),  # 27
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
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
lens = build(table, epd=epd, angle=12.5)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, angle=8.06)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
