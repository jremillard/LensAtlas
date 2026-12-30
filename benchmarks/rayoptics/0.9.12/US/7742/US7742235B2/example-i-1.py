"""Zoom lens, 6 elements, 4.75 to 18.5227 mm, f/2.91857 to 6.48639. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d10, d12, d14
    1: (1.62751, 14.3395, 2.7747, 4.5786, 0.902319),
    2: (2.21122, 6.3773, 9.0286, 3.5406, 0.870725),
    3: (2.85563, 1.356, 20.7698, 1.1596, 0.904224),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.63292, 0.0010579, -5.83521e-06, -1.81866e-07, 2.11526e-08, -8.10532e-10, 1.45996e-11),
    3: (0.0, 0.000102754, -1.002e-06, -1.5413e-07, 6.70062e-09, -8.38648e-11, 1.34371e-12),
    6: (-0.200586, -0.000290849, -4.77571e-06, 1.92564e-07, -4.44167e-08, 0.0, 0.0),
    11: (0.0, -0.000295645, -1.10027e-05, -1.41491e-06, 0.0, 0.0, 0.0),
    12: (0.0, -6.95283e-05, -2.54335e-05, -5.33846e-07, -2.96027e-08, 9.51855e-10, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (33.21619, 1.0, 1.9),  # 1
        (5.35925, 1.7791, None),
        (9.20486, 1.6, 2.14),
        (15.16452, d4, None),
        (0.0, 0.35, None),  # 5
        (4.66268, 2.5, 1.80359),
        (-20.84682, 0.4, 1.80518),
        (4.11385, 0.4769, None),
        (16.49094, 1.1441, 1.7725),
        (-16.49094, d10, None),  # 10
        (34.991, 1.52, 1.66547),
        (-20.15402, d12, None),
        (0.0, 0.78, 1.5168),
        (0.0, d14, None),  # 14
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
lens = build(table, epd=epd, angle=38.956)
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
