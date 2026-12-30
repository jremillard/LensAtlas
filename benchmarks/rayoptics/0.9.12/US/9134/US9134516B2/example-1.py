"""Zoom lens, 11 elements, 6.9 to 12.6 mm, f/3.6 to 5.8. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d7, d19
    1: (1.91667, 17.61, 13.749339),
    2: (2.11111, 8.39, 17.726204),
    3: (2.17241, 2.5, 22.369266),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.6939, 0.00018745, -7.97892e-07, 8.73931e-09, -4.94201e-11),
    4: (-7.8231, 0.000335058, -2.39539e-06, 2.38579e-08, -4.33031e-11),
    19: (-7.8154, 4.2451e-05, -4.63286e-07, 1.76308e-08, -1.79833e-10),
}  # fmt: skip


def rows(d7, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (28.0, 1.6, 1.693501),  # 1
        (8.7212, 8.5, None),
        (200.0, 1.0, 1.77377),
        (15.2455, 4.925, None),
        (55.1429, 1.0, 1.49782),  # 5
        (12.5779, 3.2623, 1.834),
        (52.4625, d7, None),
        (24.6817, 1.2, 1.58144),
        (440.2055, 4.21, None),
        (0.0, 1.0, None),  # 10
        (11.2454, 2.0, 1.49782),
        (-21.2724, 0.8, 1.744),
        (24.8416, 1.5, None),
        (15.1047, 0.8, 1.719995),
        (8.4328, 2.3031, 1.49782),  # 15
        (-56.9377, 5.3, None),
        (34.2651, 4.0, 1.49782),
        (-8.6697, 1.0, 1.77377),
        (-28.5871, d19, None),  # 19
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
lens = build(table, epd=epd, angle=50.25)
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
