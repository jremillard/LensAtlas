"""Zoom lens, 14 elements, 16.5 to 53.3 mm, f/3.6 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # entrance pupil diameter, d9, d14, d20, d25
    1: (4.58333, 29.65, 1.69, 11.08, 38.562458),
    2: (6.63265, 8.16, 7.4, 5.37, 57.903971),
    3: (9.0339, 0.69, 11.23, 1.54, 84.724546),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.4762e-05, 5.9408e-08, -7.241e-11, 6.812e-13),
}  # fmt: skip


def rows(d9, d14, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (40.043, 1.9, 1.5168),  # 1
        (16.1, 0.17, 1.55389),
        (13.9, 11.0, None),
        (-114.885, 1.4, 1.804),
        (30.106, 3.0, None),  # 5
        (120.351, 1.28, 1.804),
        (50.332, 0.1, None),
        (33.144, 3.5, 1.80518),
        (838.075, d9, None),
        (31.539, 0.9, 1.7552),  # 10
        (16.806, 4.3, 1.5168),
        (-57.15, 2.06, None),
        (24.603, 2.1, 1.51823),
        (107.987, d14, None),
        (0.0, 2.9, None),  # 15
        (-50.1, 2.75, 1.85026),
        (-14.65, 0.8, 1.7725),
        (104.52, 2.5, None),
        (0.0, 1.2, 1.5168),
        (100.452, d20, None),  # 20
        (0.0, 2.75, 1.48749),
        (-24.078, 0.1, None),
        (74.578, 4.72, 1.49782),
        (-16.452, 1.0, 1.801),
        (-49.26, d25, None),  # 25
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
lens = build(table, epd=epd, angle=42.3)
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
