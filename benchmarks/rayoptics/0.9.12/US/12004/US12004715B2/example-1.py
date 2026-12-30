"""Endoscope objective, 10 elements, 0.907 mm, f/2.95, two focus positions. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
STOP = 12

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d9, d11, d14
    1: (0.0907349, 0.2504, 0.0265, 1.8762),
    2: (0.102039, 0.711, 0.2767, 1.1654),
}


def rows(d9, d11, d14):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.38, 1.88815),  # 1
        (1.2815, 1.335, None),
        (-2.7347, 0.797, 1.51825),
        (-1.6935, 0.231, None),
        (-2.1424, 0.542, 1.72733),  # 5
        (15.3785, 0.695, 1.77621),
        (-2.5873, 0.02, None),
        (2.9604, 0.718, 1.59667),
        (-14.246, d9, None),
        (-4.4554, 0.286, 1.75453),  # 10
        (-13.9667, d11, None),
        (0.0, 0.02, None),
        (2.2922, 0.285, 1.73429),
        (1.5748, d14, None),
        (8.8855, 0.76, 1.77621),  # 15
        (-2.818, 0.032, None),
        (5.0609, 1.054, 1.69979),
        (-1.8002, 0.478, 1.97189),
        (-26.0438, 0.152, None),
        (0.0, 0.32, 1.51825),  # 20
        (0.0, 0.5, None),
        (0.0, 0.88, 1.51825),  # 22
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
lens = build(table, epd=epd, angle=79.0)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
