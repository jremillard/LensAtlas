"""Endoscope objective, 10 elements, 0.9941 mm, f/4.45, two focus positions. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
STOP = 13

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d7, d9
    1: (0.0994056, 0.3327, 1.2561),
    2: (0.0963085, 1.0978, 0.4911),
}


def rows(d7, d9):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3067, 1.88815),  # 1
        (1.1919, 0.5784, None),
        (0.0, 0.2629, 1.523),
        (0.0, 0.2717, None),
        (-2.1185, 0.2805, 1.88815),  # 5
        (3.1475, 0.7733, 1.85504),
        (-2.9912, d7, None),
        (1.5011, 0.6092, 1.48915),
        (1.8088, d9, None),
        (3.2167, 0.79, 1.55098),  # 10
        (-1.2143, 0.2805, 1.83945),
        (-4.6985, 0.0088, None),
        (0.0, 0.0263, None),
        (4.0633, 0.2805, 1.59667),
        (2.949, 0.1552, None),  # 15
        (0.0, 0.6995, 1.48915),
        (-1.4477, 0.2805, 1.97189),
        (-2.0892, 0.0857, None),
        (9.0328, 0.4807, 1.75844),
        (-7.0245, 0.3194, None),  # 20
        (0.0, 0.1753, 1.51825),
        (0.0, 0.1516, 1.51825),
        (0.0, 0.1928, None),
        (0.0, 5.1902, 1.64129),
        (0.0, 0.0, None),  # 25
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
lens = build(table, epd=epd, angle=80.1)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd, angle=79.8)
out["ih_2"] = chief_ray_height(lens)
print(json.dumps(out))
