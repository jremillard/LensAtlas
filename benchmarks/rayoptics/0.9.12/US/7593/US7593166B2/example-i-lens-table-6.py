"""Zoom lens, 7 elements, 4.75 to 16.623 mm, f/2.89 to 5.94. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d4, d11, d13, d15
    1: (1.64565, 13.4181, 2.7689, 4.7985, 0.898403),
    2: (2.25458, 5.5085, 9.1885, 4.1973, 0.878779),
    3: (2.79715, 1.356, 20.2741, 2.4331, 0.879066),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.832021, 0.000317792, -6.57172e-06, 1.25895e-06, -1.02019e-07, 3.76513e-09, -4.65581e-11),
    3: (0.0, 0.0001068, -2.12864e-06, -3.64607e-08, 4.8406e-09, -1.01672e-10, 3.27219e-12),
    6: (-0.209484, -0.000277235, -1.38421e-05, 3.37592e-06, -4.05131e-07, 0.0, 0.0),
    12: (0.0, 0.000301495, -1.62661e-05, 2.96182e-07, 0.0, 0.0, 0.0),
    13: (0.0, 0.00057428, -3.08583e-05, 6.59337e-07, -4.96844e-09, 4.22418e-11, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (32.5253, 1.0, 1.9),  # 1
        (5.00603, 1.7575, None),
        (9.84465, 1.6, 2.14),
        (19.18101, d4, None),
        (0.0, 0.35, None),  # 5
        (4.2057, 1.8, 1.80359),
        (28.2518, 0.4, 1.66052),
        (3.50466, 0.4769, None),
        (17.16501, 1.5, 1.487),
        (-4.6713, 0.4, 1.89013),  # 10
        (-7.01361, d11, None),
        (15.49506, 1.52, 1.74993),
        (-178.29, d13, None),
        (0.0, 0.78, 1.5168),
        (0.0, d15, None),  # 15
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
lens = build(table, epd=epd, angle=38.1914)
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
