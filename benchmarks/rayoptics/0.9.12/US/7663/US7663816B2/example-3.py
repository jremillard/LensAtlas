"""Camera lens, 8 elements, 35.863 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d5, d9, d16
    1: (3.5863, 7.33728, 8.77498, 38.02739),
    2: (3.57578, 6.24723, 8.55697, 39.33545),
    3: (3.52679, 1.09482, 7.52649, 45.51834),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (322.5315, -1.1761e-05, -7.7751e-09, 3.1745e-11),
}  # fmt: skip


def rows(d5, d9, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (288.3227, 2.0, 1.804),  # 1
        (36.4653, 10.25, None),
        (-529.3405, 15.85, 1.5168),
        (42.7147, 10.5, 1.816),
        (-108.9838, d5, None),  # 5
        (0.0, 0.0, None),
        (43.202, 10.3, 1.882997),
        (-58.6098, 2.0, 1.71736),
        (65.8121, d9, None),
        (0.0, 6.0, None),  # 10
        (-27.7348, 2.3, 1.84666),
        (131.7181, 1.8, None),
        (-285.66, 7.3, 1.6935),
        (-42.1982, 0.1, None),
        (347.7121, 7.5, 1.7481),  # 15
        (-31.1227, d16, None),  # 16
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
lens = build(table, epd=epd, angle=31.63)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
