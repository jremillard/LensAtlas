"""Zoom lens, 22 elements, 18.543 to 291.206 mm, f/3.62 to 5.89. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d15, d23, d29, d36, d38
    1: (5.12239, 2.157, 33.9625, 3.477, 10.5351, 1.0, 37.95254),
    2: (18.372, 53.0086, 11.4385, 11.5756, 2.4366, 5.0049, 66.293253),
    3: (49.4408, 76.4053, 2.0, 13.0122, 1.0, 10.1037, 72.767534),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.14e-06, 5.15e-10, -3.39e-11, 1.15e-13),
    24: (0.0, 5.16e-06, -1.44e-09, 0.0, 0.0),
    30: (0.0, -1.53e-05, 9.53e-10, 1.81e-11, -2.21e-13),
}  # fmt: skip


def rows(d5, d15, d23, d29, d36, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (183.8128, 2.2, 1.834),  # 1
        (68.6903, 8.8, 1.49782),
        (-504.7384, 0.1, None),
        (73.0606, 6.45, 1.59319),
        (2000.3232, d5, None),  # 5
        (84.7687, 0.1, 1.55389),
        (73.9375, 1.2, 1.834807),
        (17.062, 6.95, None),
        (-37.9316, 1.0, 1.816),
        (77.2318, 0.15, None),  # 10
        (36.2967, 5.3, 1.784723),
        (-36.2967, 0.8, None),
        (-25.7096, 1.0, 1.816),
        (66.9546, 2.05, 1.80809),
        (-589.9831, d15, None),  # 15
        (0.0, 1.0, None),
        (67.9222, 3.4, 1.59319),
        (-48.8556, 0.1, None),
        (69.8459, 2.45, 1.48749),
        (-136.5501, 0.1, None),  # 20
        (47.3651, 4.2, 1.48749),
        (-36.0896, 1.0, 1.80809),
        (-200.7347, d23, None),
        (-53.5356, 0.2, 1.55389),
        (-55.6452, 0.9, 1.696797),  # 25
        (28.7775, 2.15, 1.72825),
        (94.2002, 4.3184, None),
        (-27.4321, 1.0, 1.729157),
        (-77.9613, d29, None),
        (-362.459, 4.65, 1.58913),  # 30
        (-24.8717, 0.1, None),
        (31.1875, 5.85, 1.48749),
        (-43.3507, 1.45, None),
        (-109.5045, 1.0, 1.882997),
        (20.3576, 5.3, 1.548141),  # 35
        (-592.9568, d36, None),
        (-685.0361, 1.2, 1.48749),
        (-1867.9116, d38, None),  # 38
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
lens = build(table, epd=epd, angle=38.855)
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
