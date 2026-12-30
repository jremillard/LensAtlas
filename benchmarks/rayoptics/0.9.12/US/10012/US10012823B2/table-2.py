"""Zoom lens, 8 elements, 2.19 to 8.79 mm, f/1.45 to 2.56. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d2, d8, d9, d16, d18
    1: (1.51034, 0.49, 7.96, 4.12, 2.0, 1.39589),
    2: (3.02674, 6.65, 1.8, 2.12, 4.0, 1.40233),
    3: (3.43359, 7.46, 0.99, 0.12, 6.0, 1.40459),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -0.00152668, -2.88651e-05, 6.86983e-07, -3.1513e-08, -1.68919e-08),
    11: (0.0, 0.00150995, -3.93642e-05, 6.11169e-06, -3.77849e-07, 0.0),
}  # fmt: skip


def rows(d2, d8, d9, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (17.144, 1.63, 1.48749),  # 1
        (-98.375, d2, None),
        (-52.374, 0.4, 1.72825),
        (3.958, 1.9, None),
        (-6.767, 0.4, 1.60311),  # 5
        (27.157, 0.29, None),
        (14.121, 0.98, 1.95906),
        (-43.909, d8, None),
        (0.0, d9, None),
        (4.282, 2.23, 1.55332),  # 10
        (-10.588, 0.15, None),
        (6.209, 1.29, 1.6968),
        (-25.91, 0.4, 1.90366),
        (3.358, 0.81, None),
        (6.084, 1.56, 1.497),  # 15
        (-7.195, d16, None),
        (0.0, 0.8, 1.51633),
        (0.0, d18, None),  # 18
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
lens = build(table, epd=epd, angle=44.1)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
lens = build(table, epd=epd, angle=15.5)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, angle=10.1)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
