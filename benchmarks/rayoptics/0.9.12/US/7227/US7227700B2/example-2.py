"""Zoom lens, 10 elements, 6.28 to 21 mm, f/2.66 to 5.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d6, d7, d16, d23
    1: (0.628009, 12.08055, 12.0, 6.58002, 0.990277),
    2: (1.15001, 0.3, 8.80879, 14.74501, 0.990482),
    3: (2.09999, 0.3, 0.6605, 29.60466, 0.990988),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.5349, -3.0203e-05, 9.0522e-08, -4.251e-10, -2.1943e-11),
    9: (-0.4789, 0.0, 2.9909e-07, 1.1243e-08, -4.7738e-11),
    17: (0.0404, -6.4617e-06, -9.3515e-08, 1.5969e-08, -1.6626e-10),
}  # fmt: skip


def rows(d6, d7, d16, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (33.1661, 2.2, 1.79248),  # 1
        (7.3301, 6.0, None),
        (-19.1, 1.4, 1.497),
        (-482.0106, 2.8, None),
        (40.6647, 2.4, 1.79504),  # 5
        (-98.6176, d6, None),
        (0.0, d7, None),
        (0.0, 0.5, None),
        (9.2906, 2.6, 1.58332),
        (-54.8308, 0.6, None),  # 10
        (10.0228, 3.0, 1.6393),
        (-11.5553, 0.9, 1.834),
        (6.9627, 1.0, None),
        (20.1915, 0.8, 1.801),
        (6.7448, 3.0, 1.497),  # 15
        (-23.4554, d16, None),
        (15.7144, 3.6, 1.60602),
        (-50.4093, 0.9, 1.84666),
        (872.601, 1.13716, None),
        (0.0, 2.76, 1.5168),  # 20
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),
        (0.0, d23, None),  # 23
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
lens = build(table, epd=epd, angle=43.635)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
