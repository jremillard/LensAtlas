"""Zoom lens, 18 elements, 16.48 to 33.95 mm, f/4.1. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d9, d12, d14, d22, d30
    1: (4.01951, 29.38, 4.49, 3.17, 12.5, 38.580767),
    2: (5.85366, 12.29, 6.04, 6.27, 5.44, 50.279793),
    3: (8.28049, 2.1, 4.72, 8.65, 1.25, 67.093506),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.02e-05, 1.549e-08, -2.904e-12, -5.504e-15, 3.829e-18),
    2: (-0.987, -6.833e-06, -4.836e-08, 1.534e-10, 0.0, 0.0),
    7: (4.374, 1.866e-05, 1.958e-08, -4.067e-11, 0.0, 0.0),
    30: (12.944, 1.097e-05, 1.562e-08, -4.875e-11, 1.846e-13, -3.267e-17),
}  # fmt: skip


def rows(d9, d12, d14, d22, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (62.094, 3.0, 1.76684),  # 1
        (14.301, 11.26, None),
        (-133.42, 1.55, 1.883),
        (227.977, 2.78, None),
        (-61.001, 1.5, 1.883),  # 5
        (52.858, 0.44, 1.55389),
        (96.032, 1.5, None),
        (41.48, 6.14, 1.69895),
        (-69.496, d9, None),
        (35.662, 1.05, 1.84666),  # 10
        (19.096, 4.93, 1.60342),
        (-115.677, d12, None),
        (65.732, 2.83, 1.51823),
        (-65.732, d14, None),
        (0.0, 3.22, None),  # 15
        (-144.424, 2.12, 1.70154),
        (-30.767, 1.0, 1.883),
        (36.062, 2.71, None),
        (-24.016, 0.8, 1.883),
        (-40.243, 0.4, None),  # 20
        (81.135, 2.62, 1.84666),
        (-57.748, d22, None),
        (31.111, 7.93, 1.49782),
        (-39.591, 1.1, 1.834),
        (78.618, 5.98, 1.49782),  # 25
        (-44.322, 0.15, None),
        (39.175, 1.1, 1.883),
        (20.218, 12.25, 1.48749),
        (-45.139, 1.6, 1.8061),
        (-76.729, d30, None),  # 30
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
lens = build(table, epd=epd, angle=54.0)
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
