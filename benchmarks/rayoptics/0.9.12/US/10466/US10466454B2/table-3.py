"""Zoom lens, 12 elements, 18.477 to 53.5 mm, f/3.63 to 5.63. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d3, d10, d22
    1: (5.09008, 1.0, 13.187, 17.322517),
    2: (7.29144, 14.075, 5.026, 26.487644),
    3: (9.50266, 25.532, 1.0, 34.937776),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -8.92993e-06, -3.84277e-08, 5.03368e-10, -1.64069e-12),
    17: (0.0, 4.87068e-06, -6.89267e-08, 0.0, 0.0),
    21: (0.0, -3.24561e-05, -9.1028e-07, 2.25192e-08, -6.24358e-10),
}  # fmt: skip


def rows(d3, d10, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (54.753, 1.5, 1.84666),  # 1
        (38.695, 5.554, 1.59319),
        (-34295.201, d3, None),
        (78.694, 0.16, 1.55389),
        (98.152, 1.2, 1.83481),  # 5
        (10.847, 3.606, None),
        (-970.417, 1.0, 1.83481),
        (23.052, 1.059, None),
        (17.651, 2.718, 1.80518),
        (124.24, d10, None),  # 10
        (756.198, 1.53, 1.744),
        (-42.339, 3.919, None),
        (0.0, 2.0, None),
        (10.744, 4.744, 1.49782),
        (-14.187, 0.8, 1.85026),  # 15
        (-36.052, 2.298, None),
        (61.167, 0.8, 1.7432),
        (25.724, 3.68, None),
        (40.116, 2.998, 1.62004),
        (-27.927, 2.317, None),  # 20
        (-8.706, 1.0, 1.90366),
        (-17.386, d22, None),  # 22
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
lens = build(table, epd=epd, angle=39.444)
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
