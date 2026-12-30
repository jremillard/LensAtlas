"""Zoom lens, 13 elements, 18.401 to 52.001 mm, f/3.53 to 5.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # entrance pupil diameter, d3, d9, d11, d24
    1: (4.60024, 0.28473, 3.1228, 14.83468, 10.461973),
    2: (7.99954, 5.43545, 2.74904, 5.40185, 16.2365),
    3: (13.0002, 26.08863, 4.64651, 1.15494, 18.161435),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (84.1749, 0.000674722, 2.72415e-05, -1.81387e-09, -2.78024e-07),
    19: (0.0, 0.000493035, 5.50621e-05, -3.63208e-06, -3.05333e-07),
}  # fmt: skip


def rows(d3, d9, d11, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (38.2502, 1.2, 1.84666),  # 1
        (26.7321, 9.0, 1.755),
        (70.874, d3, None),
        (30.2911, 1.0, 1.90366),
        (12.6889, 6.0, None),  # 5
        (35.9312, 1.0, 1.8042),
        (17.189, 1.0, None),
        (16.2094, 4.0, 1.92286),
        (59.1857, d9, None),
        (-45.6003, 1.0, 1.8061),  # 10
        (98.5667, d11, None),
        (53.9062, 1.0, 1.8042),
        (-107.1675, 0.7, None),
        (9.1711, 2.6, 1.755),
        (-24.2257, 0.6, 1.84666),  # 15
        (41.568, 1.0, None),
        (0.0, 1.8944, None),
        (199.8522, 1.0, 1.5168),
        (-100.0, 1.0, None),
        (-27.5815, 3.9125, 1.51823),  # 20
        (-3.8056, 1.0, 1.816),
        (114.5395, 0.1, None),
        (36.4834, 2.3, 1.64769),
        (-48.3556, d24, None),  # 24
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
lens = build(table, epd=epd, angle=38.36)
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
