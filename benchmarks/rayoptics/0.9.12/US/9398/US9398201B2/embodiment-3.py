"""Zoom lens, 18 elements, 14.56 to 239.9977 mm, f/3.64005 to 6.55272. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d13, d28, d30, d32, d34
    1: (3.99995, 0.45, 31.3272, 1.5536, 6.4616, 0.45, 18.819272),
    2: (10.3337, 30.3728, 7.5758, 6.2259, 6.9293, 15.6534, 18.818897),
    3: (36.6257, 64.1617, 1.0, 1.6, 13.9918, 29.4894, 18.813477),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 4.95875e-05, 9.01806e-08, -2.48303e-10, 4.55887e-12),
    24: (0.0, -2.41997e-05, 0.0, 0.0, 0.0),
    30: (0.0, -2.17117e-05, -9.9619e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d28, d30, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (95.8726, 1.8, 1.68893),  # 1
        (56.4638, 6.1115, 1.497),
        (-499.0737, 0.2, None),
        (62.8733, 3.6162, 1.497),
        (190.296, d5, None),  # 5
        (48.9469, 1.0, 1.883),
        (13.9483, 6.2519, None),
        (-46.9348, 0.7, 1.83481),
        (62.7227, 0.2, None),
        (28.8312, 2.9059, 1.94595),  # 10
        (-193.3659, 2.0288, None),
        (-21.4908, 0.7, 1.8042),
        (-62.2323, d13, None),
        (0.0, 1.5, None),
        (15.7469, 1.404, 1.92286),  # 15
        (22.249, 0.6769, None),
        (45.7086, 0.8, 1.80998),
        (31.1586, 0.2, None),
        (16.9702, 3.429, 1.48749),
        (-44.4315, 0.2, None),  # 20
        (39.7576, 0.6, 1.80518),
        (10.9373, 2.0536, 1.48749),
        (18.672, 1.5344, None),
        (24.1437, 4.6066, 1.525),
        (-15.4121, 0.6, 1.56732),  # 25
        (-37.6011, 1.478, None),
        (102.8728, 1.82, 1.51823),
        (-30.1785, d28, None),
        (72.4647, 0.7, 1.525),
        (12.8392, d30, None),  # 30
        (-14.9697, 0.7, 1.59282),
        (-26.8493, d32, None),
        (-99.7809, 3.122, 1.71736),
        (-31.86, d34, None),  # 34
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
lens = build(table, epd=epd, angle=39.767)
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
