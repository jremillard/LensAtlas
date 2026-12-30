"""Zoom lens, 8 elements, 5.15 to 38.82 mm, f/3.03 to 6.08. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d4, d10, d19, d21, d23
    1: (1.69967, 0.42, 13.98, 4.69, 3.02, 1.05775),
    2: (2.99713, 5.41, 6.46, 4.88, 5.52, 1.05252),
    3: (6.38487, 12.22, 0.68, 20.33, 3.46, 1.05379),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0362105, -3.21235e-05, 4.34339e-06, -1.89145e-07),
    12: (-0.66859, -0.000196155, -3.71688e-05, -2.24966e-06),
    13: (0.0, 0.000187374, -6.47688e-05, 0.0),
    20: (-0.923793, 2.11181e-05, 2.71907e-06, -5.37025e-08),
}  # fmt: skip


def rows(d4, d10, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.0, None),  # 1
        (18.275, 0.6, 1.92286),
        (14.029, 2.75, 1.7725),
        (94.141, d4, None),
        (247.891, 0.5, 1.85135),  # 5
        (5.824, 2.65, None),
        (-21.004, 0.4, 1.48749),
        (17.123, 0.1, None),
        (9.825, 1.08, 1.95906),
        (20.517, d10, None),  # 10
        (0.0, -0.4, None),
        (4.786, 1.55, 1.76802),
        (-40.494, 0.2, None),
        (0.0, 0.0, None),
        (6.204, 0.45, 1.92286),  # 15
        (3.471, 1.0, None),
        (0.0, 0.0, None),
        (0.0, 1.0, None),
        (0.0, d19, None),
        (11.62, 1.71, 1.58313),  # 20
        (-3000.0, d21, None),
        (0.0, 0.8, 1.51633),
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
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, angle=5.7)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
