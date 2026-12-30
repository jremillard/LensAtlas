"""Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.9. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d7, d12, d17, d22
    1: (5.13889, 31.694, 2.6, 10.588, 38.293556),
    2: (7.54348, 9.473, 7.957, 5.231, 55.149626),
    3: (9.05085, 2.002, 12.188, 1.0, 74.822749),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.4135e-05, 3.2982e-08, 7.9053e-11, 3.8408e-13),
}  # fmt: skip


def rows(d7, d12, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (120.075, 1.9, 1.5168),  # 1
        (16.0, 0.17, 1.55389),
        (13.619, 9.5, None),
        (-82.2133, 1.5, 1.5168),
        (31.2246, 0.5, None),  # 5
        (28.2589, 2.9, 1.72825),
        (94.9739, d7, None),
        (31.7022, 1.0, 1.80518),
        (18.6003, 4.0, 1.5168),
        (-40.8517, 4.6, None),  # 10
        (23.4934, 2.0, 1.618),
        (50.1283, d12, None),
        (0.0, 2.0, None),
        (-38.605, 2.5, 1.85026),
        (-11.2143, 0.9, 1.804),  # 15
        (81.8324, 4.3, None),
        (0.0, d17, None),
        (-169.228, 2.9, 1.5168),
        (-26.8105, 0.1, None),
        (74.6396, 5.6, 1.49782),  # 20
        (-16.9392, 1.0, 1.85026),
        (-36.9823, d22, None),  # 22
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
