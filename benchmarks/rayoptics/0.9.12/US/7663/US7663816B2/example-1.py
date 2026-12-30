"""Camera lens, 10 elements, 36 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d5, d8, d17
    1: (3.60003, 7.40434, 7.75179, 38.02909),
    2: (3.58999, 6.32841, 7.55812, 39.29868),
    3: (3.54236, 1.1551, 6.62693, 45.40319),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    12: (194.0, -2.0873e-07, -1.2426e-05, 0.0, 2.7998e-09, 0.0, -5.1736e-11, 0.0, 1.7973e-13, 0.0, -8.9748e-17),
}  # fmt: skip


def rows(d5, d8, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (115.1525, 2.0, 1.816),  # 1
        (31.1674, 9.0, None),
        (-215.844, 15.85, 1.5168),
        (38.1486, 10.5, 1.816),
        (-101.0097, d5, None),  # 5
        (39.4576, 10.3, 1.882997),
        (-52.1142, 2.0, 1.71736),
        (42.9666, d8, None),
        (0.0, 5.0, None),
        (-28.2121, 2.3, 1.72825),  # 10
        (233.7456, 1.6, None),
        (-224.2964, 2.5, 1.7433),
        (-1000.0, 5.5, 1.6968),
        (-38.4371, 0.1, None),
        (309.0744, 1.8, 1.57501),  # 15
        (53.875, 9.5, 1.603001),
        (-30.9322, d17, None),  # 17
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
lens = build(table, epd=epd, angle=31.53)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
