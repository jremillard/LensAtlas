"""Zoom lens, 15 elements, 17.51 to 82.4502 mm, f/3.60511 to 5.76808. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # entrance pupil diameter, d4, d10, d15, d19, d24, d26
    1: (4.85699, 1.0018, 26.5949, 1.6315, 3.1, 16.6064, 14.949377),
    2: (7.67972, 14.8023, 11.5591, 2.8668, 7.8056, 11.9008, 14.949319),
    3: (14.2942, 26.6821, 1.0, 1.546, 11.9949, 7.7121, 14.948041),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.9937e-06, -8.81281e-10, 0.0, 0.0),
    7: (0.0, 8.3291e-06, -1.83944e-07, 3.18843e-09, -2.47872e-11),
    15: (0.0, 9.53487e-05, -1.73705e-08, 7.95402e-09, -1.09002e-10),
    17: (0.0, -2.69939e-06, -7.00806e-08, 2.96797e-10, -2.76709e-12),
    26: (0.0, 8.41206e-06, -6.10967e-08, -3.496e-11, 5.55153e-13),
}  # fmt: skip


def rows(d4, d10, d15, d19, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (46.1155, 1.2, 1.84666),  # 1
        (29.1707, 8.5357, 1.72916),
        (-411.9202, 0.153, 1.5134),
        (-262.5207, d4, None),
        (-228.3628, 0.95, 1.91082),  # 5
        (13.0101, 3.8447, None),
        (-34.2734, 1.2, 1.694),
        (30.4035, 0.15, None),
        (22.1151, 2.4321, 1.94595),
        (236.7969, d10, None),  # 10
        (13.572, 3.0347, 1.68893),
        (113.012, 0.15, None),
        (36.6491, 0.6, 1.90366),
        (10.8668, 3.1192, 1.5067),
        (847.0888, d15, None),  # 15
        (0.0, 3.5, None),
        (35.484, 3.3315, 1.587),
        (-10.063, 0.5, 1.84666),
        (-17.9442, d19, None),
        (32.6858, 0.6, 1.91082),  # 20
        (12.8301, 2.612, None),
        (-9.6004, 0.5, 1.7725),
        (-78.4058, 3.3398, 1.7495),
        (-11.244, d24, None),
        (22.207, 4.3624, 1.5067),  # 25
        (130.9673, d26, None),  # 26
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
lens = build(table, epd=epd, angle=34.9558)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=15.4331)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=7.1453)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
