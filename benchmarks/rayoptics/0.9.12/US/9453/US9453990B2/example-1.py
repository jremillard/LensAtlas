"""Zoom lens, 12 elements, 4.63 to 135 mm, f/3.61 to 10. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d11, d18, d20, d23
    1: (1.28255, 0.71, 17.58, 0.68, 1.67, 7.81),
    2: (3.72613, 13.37, 4.98, 4.2, 2.25, 15.48),
    3: (13.5, 26.18, 0.45, 9.95, 22.89, 0.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (1.08383, -0.000360033, 2.52054e-05, -9.60692e-07, 4.5879e-07),
    13: (0.0, 0.000473779, 6.00253e-05, -5.23633e-06, 8.15817e-07),
    17: (0.0, 0.00121522, 0.000154155, -1.94984e-05, 2.18702e-06),
    18: (-8.00316, -0.000277078, 0.000104005, -5.06667e-06, 8.14801e-07),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (40.634, 0.8, 1.90798),  # 1
        (23.816, 3.0, 1.497),
        (285.98, 0.1, None),
        (26.539, 2.2, 1.713),
        (156.038, d5, None),  # 5
        (3702.482, 0.42, 1.883),
        (5.554, 2.91, None),
        (-19.501, 0.4, 1.804),
        (29.379, 0.1, None),
        (11.616, 1.29, 1.95906),  # 10
        (47.059, d11, None),
        (8.677, 1.3, 1.62263),
        (-21.504, 1.65, None),
        (0.0, 0.75, None),
        (15.701, 0.5, 1.90798),  # 15
        (7.501, 0.44, None),
        (-85.397, 1.4, 1.55332),
        (-9.707, d18, None),
        (-122.836, 0.4, 1.883),
        (23.859, d20, None),  # 20
        (15.838, 2.8, 1.7725),
        (-27.112, 0.5, 1.95906),
        (-81.077, d23, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.33, None),  # 25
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
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=10.61)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
