"""Endoscope objective, 10 elements, 0.9441 mm, f/4.27, two focus positions. RayOptics 0.9.12.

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
    1: (0.0944102, 0.2743, 0.8169),
    2: (0.0920499, 0.6204, 0.4708),
}


def rows(d7, d9):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (15.4934, 0.3067, 1.88815),  # 1
        (1.0334, 0.6223, None),
        (0.0, 0.2629, 1.523),
        (0.0, 0.2279, None),
        (-2.1616, 0.2805, 1.88815),  # 5
        (1.6293, 0.7353, 1.85504),
        (-4.3089, d7, None),
        (1.2585, 0.6138, 1.48915),
        (1.7264, d9, None),
        (2.6012, 0.75, 1.55098),  # 10
        (-0.923, 0.2805, 1.83945),
        (-4.488, 0.0088, None),
        (0.0, 0.0263, None),
        (2.4949, 0.2805, 1.59667),
        (2.1237, 0.1501, None),  # 15
        (13.2768, 0.9006, 1.48915),
        (-1.3281, 0.2805, 1.97189),
        (-1.9322, 0.0805, None),
        (17.3989, 0.4762, 1.75844),
        (-5.1127, 0.2854, None),  # 20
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
lens = build(table, epd=epd, angle=80.0)
out["ih_2"] = chief_ray_height(lens)
print(json.dumps(out))
