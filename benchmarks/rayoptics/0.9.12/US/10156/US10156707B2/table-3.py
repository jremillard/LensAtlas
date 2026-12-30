"""Zoom lens, 8 elements, 4.63 to 34.92 mm, f/3.81 to 6.83942. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # entrance pupil diameter, d3, d9, d14, d16, d20
    1: (1.21522, 0.4, 10.19987, 4.7875, 2.59965, 0.600298),
    2: (1.72828, 1.58487, 5.13906, 9.2948, 2.84966, 0.600558),
    3: (2.91753, 7.5502, 2.83506, 11.17093, 3.95153, 0.600727),
    4: (5.1057, 12.12811, 0.5704, 14.0375, 3.49965, 0.600829),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.31891e-05, 3.67047e-08, 0.0, 0.0),
    6: (0.0, -0.002626, 5.99532e-05, 8.21675e-06, -3.25393e-07),
    7: (0.0, -0.00278015, 0.000173673, -7.25525e-07, 0.0),
    11: (0.0, -0.00109066, 0.0, 0.0, 0.0),
    12: (0.0, 0.00218089, 0.0, 0.0, 0.0),
    14: (0.1731, 0.00193942, 0.000389327, 2.11441e-05, 0.0),
    15: (0.0, 0.000159177, 6.48193e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (15.3926, 0.4, 1.84666),  # 1
        (11.1253, 2.4, 1.62263),
        (-188.5599, d3, None),
        (-110.8316, 0.3, 1.83481),
        (4.9051, 1.9, None),  # 5
        (-33.6723, 0.7, 1.53113),
        (8.9314, 0.1, None),
        (7.8592, 1.0, 1.94595),
        (18.0, d9, None),
        (0.0, 0.2, None),  # 10
        (3.9086, 2.0, 1.58913),
        (-8.4504, 0.2, None),
        (46.8242, 1.1, 1.63551),
        (4.4257, d14, None),
        (28.5749, 1.3, 1.53113),  # 15
        (-34.5274, d16, None),
        (0.0, 0.21, 1.5168),
        (0.0, 0.39, None),
        (0.0, 0.5, 1.5168),
        (0.0, d20, None),  # 20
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
lens = build(table, epd=epd, angle=42.0932)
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
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
