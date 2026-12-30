"""Zoom lens, 13 elements, 28.1 to 81.2 mm, f/3.7 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # entrance pupil diameter, d3, d9, d11, d20, d24
    1: (7.59459, 3.0, 16.88, 4.24, 9.96, 14.66),
    2: (8.28571, 0.1, 8.08, 4.86, 9.34, 25.76),
    3: (14.0, 35.55, 1.2, 5.09, 9.11, 31.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -2.61235e-06, 3.8774e-09, -1.26453e-11, 2.36388e-14),
    13: (0.0, -2.55225e-05, -2.85293e-08, -2.25512e-09, 2.62109e-11),
    22: (0.0, 7.13545e-06, -3.87577e-08, 4.32982e-10, -1.32702e-12),
}  # fmt: skip


def rows(d3, d9, d11, d20, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (56.3898, 2.0, 1.80518),  # 1
        (38.682, 11.0, 1.63854),
        (343.2075, d3, None),
        (129.4511, 1.5, 1.804),
        (14.8481, 8.8, None),  # 5
        (-162.5392, 1.0, 1.6968),
        (30.4039, 0.1, None),
        (23.1811, 4.0, 1.7552),
        (232.6964, d9, None),
        (21.4215, 3.0, 1.48749),  # 10
        (-94.2244, d11, None),
        (0.0, 1.0, None),
        (74.0303, 4.0, 1.61881),
        (-13.2841, 1.0, 1.6727),
        (-42.7602, 2.0, None),  # 15
        (-60.0, 2.8, 1.7552),
        (-15.8382, 1.0, 1.6727),
        (42.0, 2.0, None),
        (110.9609, 2.0, 1.54072),
        (-40.9338, d20, None),  # 20
        (-250.0, 4.0, 1.58913),
        (-36.0, 3.7, None),
        (-20.9907, 2.2, 1.63854),
        (-271.6504, d24, None),
        (0.0, 2.0, 1.5168),  # 25
        (0.0, 0.1, None),  # 26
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
lens = build(table, epd=epd, angle=39.0)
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
