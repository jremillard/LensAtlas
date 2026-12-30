"""Zoom lens, 17 elements, 18.5 to 137.5 mm, f/3.37 to 5.87. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d14, d15, d18, d21, d24, d29
    1: (5.48961, 1.5, 21.923, 6.423, 3.063, 2.5, 10.064, 38.013392),
    2: (13.7081, 28.095, 5.441, 4.512, 4.974, 6.346, 6.218, 69.756873),
    3: (23.4242, 44.228, 3.0, 2.0, 7.486, 7.564, 5.0, 76.19941),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (10.2598, 6.09566e-06, -4.17845e-08, 1.5323e-10, -3.43299e-13),
    16: (-1.5485, -1.67764e-05, 1.74753e-08, -1.4282e-10, 0.0),
    22: (-0.3275, 8.48847e-06, -1.22182e-08, 1.81567e-10, 0.0),
}  # fmt: skip


def rows(d5, d14, d15, d18, d21, d24, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (198.0585, 2.0, 1.84666),  # 1
        (71.0593, 8.436, 1.59319),
        (-281.2745, 0.1, None),
        (64.3516, 4.808, 1.816),
        (209.7899, d5, None),  # 5
        (91.7725, 0.15, 1.55389),
        (87.5466, 1.2, 1.7725),
        (13.5061, 5.769, None),
        (-35.0552, 1.0, 1.816),
        (42.8672, 0.839, None),  # 10
        (31.6462, 5.245, 1.84666),
        (-26.4739, 0.392, None),
        (-23.1802, 1.0, 1.883),
        (937.7494, d14, None),
        (0.0, d15, None),  # 15
        (28.1133, 5.0, 1.48749),
        (-30.8336, 1.0, 1.84666),
        (-46.1545, d18, None),
        (34.2511, 1.0, 2.00069),
        (23.7294, 5.4, 1.49782),  # 20
        (-34.5514, d21, None),
        (-77.1085, 1.4, 1.7725),
        (17.7029, 2.768, 1.84666),
        (31.2636, d24, None),
        (182.8242, 3.97, 1.57221),  # 25
        (-34.4813, 0.1, None),
        (37.3517, 6.951, 1.48749),
        (-21.1812, 1.3, 1.90265),
        (-119.332, d29, None),  # 29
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
lens = build(table, epd=epd, angle=39.05)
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
