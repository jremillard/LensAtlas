"""Endoscope objective, 10 elements, 1.174 mm, f/4.92, two focus positions. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
STOP = 10

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d10, d12, d15
    1: (0.117434, 0.16, 0.02, 0.6962),
    2: (0.124191, 0.3448, 0.2955, 0.2359),
}


def rows(d10, d12, d15):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.385, 1.88815),  # 1
        (1.4871, 2.377, None),
        (0.0, 0.5, 1.49557),
        (0.0, 0.606, None),
        (-43.4711, 2.0, 1.77621),  # 5
        (-1.9369, 0.447, 1.59911),
        (-10.2589, 0.02, None),
        (2.7843, 0.717, 1.59667),
        (-27.1989, 0.406, None),
        (0.0, d10, None),  # 10
        (-4.6572, 0.24, 1.51977),
        (-34.2554, d12, None),
        (4.3339, 0.18, 1.70442),
        (1.4414, 0.478, 1.48915),
        (2.1269, d15, None),  # 15
        (2.6219, 0.638, 1.77621),
        (-6.8528, 0.606, None),
        (-3.6963, 0.874, 1.69979),
        (-1.7059, 0.478, 1.93429),
        (-3.3679, 0.2, None),  # 20
        (0.0, 0.45, 1.51825),
        (0.0, 0.821, None),
        (0.0, 0.55, 1.88815),  # 23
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
lens = build(table, epd=epd, angle=60.4)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
