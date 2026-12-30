"""Endoscope objective, 10 elements, 0.9947 mm, f/4.52, two focus positions. RayOptics 0.9.12.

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
    1: (0.0994749, 0.1846, 1.0867),
    2: (0.0958176, 0.8664, 0.3905),
}


def rows(d7, d9):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.2453, 1.88815),  # 1
        (1.1884, 0.5341, None),
        (0.0, 0.2629, 1.523),
        (0.0, 0.2717, None),
        (-2.5043, 0.2805, 1.88815),  # 5
        (1.5899, 0.7325, 1.85504),
        (-3.5377, d7, None),
        (1.3944, 0.6181, 1.48915),
        (1.8293, d9, None),
        (7.7068, 0.8528, 1.55098),  # 10
        (-0.8775, 0.3067, 2.01169),
        (-1.6289, 0.0213, None),
        (0.0, 0.018, None),
        (-19.4973, 0.2805, 1.59667),
        (6.9441, 0.1011, None),  # 15
        (0.0, 0.9144, 1.48915),
        (-1.7532, 0.2805, 1.97189),
        (-2.1584, 0.0779, None),
        (23.2447, 0.4121, 1.75844),
        (-8.1625, 0.3194, None),  # 20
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
lens = build(table, epd=epd, angle=80.2)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd, angle=80.1)
out["ih_2"] = chief_ray_height(lens)
print(json.dumps(out))
