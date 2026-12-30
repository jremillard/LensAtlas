"""Zoom lens, 10 elements, 6.28 to 21 mm, f/2.67 to 5.13. RayOptics 0.9.12.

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
    1: (0.627998, 15.37846, 11.0, 9.07667, 0.990091),
    2: (1.15, 0.3, 10.52327, 17.55854, 0.99017),
    3: (2.09999, 0.3, 2.05746, 32.99488, 0.9904),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.6945, 1.0491e-05, 2.012e-07, -5.727e-12, -4.7854e-12),
    9: (-0.5922, -4.7407e-07, 3.2643e-08, 1.1549e-08, -1.9251e-10),
    17: (0.6047, -1.9841e-05, -4.0126e-07, 1.2777e-08, -1.2553e-10),
}  # fmt: skip


def rows(d6, d7, d16, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (34.1403, 2.0, 1.8047),  # 1
        (8.2723, 6.0, None),
        (-30.361, 1.3, 1.497),
        (16.4423, 2.0, None),
        (22.2282, 2.7, 1.85026),  # 5
        (-212.2667, d6, None),
        (0.0, d7, None),
        (0.0, 0.5, None),
        (10.4486, 2.6, 1.60602),
        (-95.3055, 0.6, None),  # 10
        (11.7898, 3.0, 1.65844),
        (-14.5069, 0.9, 1.8044),
        (8.0271, 0.9, None),
        (30.7399, 0.9, 1.72342),
        (7.2443, 2.6, 1.497),  # 15
        (-18.3656, d16, None),
        (14.4548, 3.6, 1.60602),
        (-53.0, 0.9, 1.84666),
        (167.8106, 0.85672, None),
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
lens = build(table, epd=epd, angle=43.64)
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
