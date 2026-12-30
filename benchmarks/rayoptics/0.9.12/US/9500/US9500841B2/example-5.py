"""Zoom lens, 8 elements, 5.1 to 24.47 mm, f/3.4 to 6.52. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d6, d14, d16, d18
    1: (1.5, 22.17, 3.74, 3.05, 3.25),
    2: (1.9171, 11.44, 2.02, 17.22, 1.52),
    3: (3.75307, 1.0, 10.02, 20.93, 0.3),
}

ASPHERES = {  # surface: K, A4, A6
    1: (-1.042, 2.32644e-05, 0.0),
    2: (-1.02, 0.000126305, 0.0),
    5: (0.0, 0.000148852, 0.0),
    6: (0.0, 3.64996e-05, 0.0),
    8: (-1.444, 0.000311175, 1.58835e-07),
    9: (0.0, 0.000114588, -7.67453e-07),
    17: (0.0, -0.000572695, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-25.863, 0.77, 1.7432),  # 1
        (7.502, 1.95, None),
        (0.0, 8.7, 1.883),
        (0.0, 0.4, None),
        (-37.022, 1.33, 1.63493),  # 5
        (-15.121, d6, None),
        (0.0, 0.3, None),
        (6.996, 2.73, 1.497),
        (-20.559, 0.1, None),
        (8.318, 2.4, 1.52249),  # 10
        (-22.894, 0.5, 1.883),
        (5.652, 0.7, None),
        (10.058, 1.36, 1.497),
        (889.586, d14, None),
        (19.572, 0.8, 1.52542),  # 15
        (9.077, d16, None),
        (17.377, 2.09, 1.52542),
        (-15.0, d18, None),
        (0.0, 0.3, 1.51633),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 22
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
lens = build(table, epd=epd, angle=41.27)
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
