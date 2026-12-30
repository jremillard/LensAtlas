"""Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.7 to 6.1. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d7, d12, d16, d21
    1: (5.0, 31.694, 2.6, 15.164, 37.624283),
    2: (7.38298, 9.473, 7.957, 9.807, 54.432262),
    3: (8.7541, 2.002, 12.188, 5.576, 74.106503),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.7914e-05, 5.5403e-08, -4.7221e-11, 1.0722e-12),
    14: (-1.0, -2.1349e-06, -1.7205e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d12, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (76.6711, 1.9, 1.5168),  # 1
        (16.196, 0.15, 1.55389),
        (13.6679, 9.2, None),
        (-108.01, 1.5, 1.5168),
        (25.3227, 1.2, None),  # 5
        (24.5263, 2.9, 1.71736),
        (66.3231, d7, None),
        (28.305, 1.0, 1.79504),
        (16.5196, 3.8, 1.5168),
        (-40.0046, 5.9, None),  # 10
        (23.3582, 2.4, 1.5186),
        (46.9081, d12, None),
        (0.0, 0.4, None),
        (-37.8179, 2.4, 1.85026),
        (-12.0629, 1.0, 1.804),  # 15
        (99.4328, d16, None),
        (-345.92, 2.5, 1.5168),
        (-23.826, 0.1, None),
        (61.6524, 5.7, 1.48749),
        (-17.9642, 1.0, 1.85026),  # 20
        (-49.0586, d21, None),  # 21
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
lens = build(table, epd=epd, angle=38.7)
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
