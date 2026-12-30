"""Zoom lens, 15 elements, 10.46 to 109.74 mm, f/3.44 to 5.82. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d13, d21, d28, d34
    1: (3.0407, 1.215, 19.3561, 3.9839, 16.6826, 0.499801),
    2: (4.43171, 7.1571, 11.5968, 3.1655, 25.4596, 0.499664),
    3: (7.15152, 16.9157, 5.901, 2.4256, 40.0551, 0.499138),
    4: (18.8557, 35.4168, 1.1431, 1.7341, 46.1067, 0.498714),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.0478, -3.8614e-05, -7.2033e-07, 6.1427e-09, -1.5661e-10),
    21: (7.3591, -0.00011844, -1.3067e-06, 2.2047e-08, -2.6218e-10),
    23: (-4.9075, 0.00012366, 1.4884e-06, -2.0992e-08, 2.4454e-10),
}  # fmt: skip


def rows(d5, d13, d21, d28, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (54.9132, 1.2, 1.92286),  # 1
        (40.4059, 4.45, 1.497),
        (-1897.1986, 0.5, None),
        (40.4477, 2.8, 1.64),
        (98.7042, d5, None),  # 5
        (370.5922, 1.0, 1.80139),
        (9.5194, 3.8, None),
        (-97.8941, 0.85, 1.816),
        (20.0558, 0.1, None),
        (16.4401, 3.55, 1.8081),  # 10
        (-33.737, 0.45, None),
        (-24.3486, 0.85, 1.7725),
        (63.0598, d13, None),
        (0.0, 0.5, None),
        (15.4466, 2.2, 1.60311),  # 15
        (-53.3583, 0.5, None),
        (24.0825, 2.4, 1.497),
        (-18.9991, 0.8, 1.883),
        (-134.6538, 2.1, None),
        (-14.6682, 1.0, 1.8061),  # 20
        (-75.0591, d21, None),
        (24.3229, 3.3, 1.61881),
        (-20.3832, 0.5, None),
        (504.3896, 2.95, 1.603),
        (-10.3821, 0.8, 1.7725),  # 25
        (156.6977, 1.38, None),
        (-17.0835, 1.7, 1.51633),
        (-13.0447, d28, None),
        (0.0, 1.0, 1.5168),
        (0.0, 1.5, None),  # 30
        (0.0, 1.87, 1.5168),
        (0.0, 0.4, None),
        (0.0, 0.7, 1.5168),
        (0.0, d34, None),  # 34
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
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[27:-1])
lens = build(table, epd=epd, angle=40.575)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[27:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[27:-1])
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[27:-1])
print(json.dumps(out))
