"""Endoscope objective, 9 elements, 1.064 mm, f/3.92, two focus positions. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
STOP = 12

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d9, d12, d14
    1: (0.106363, 0.115, 0.0333, 1.5),
    2: (0.130915, 0.502, 0.7842, 0.3621),
}


def rows(d9, d12, d14):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.38, 1.88815),  # 1
        (1.1477, 1.498, None),
        (0.0, 0.5, 1.51825),
        (0.0, 0.606, None),
        (-6.4863, 2.0, 1.77621),  # 5
        (-1.5836, 0.45, 1.59911),
        (-4.0682, 0.02, None),
        (5.5995, 0.717, 1.59667),
        (-7.9918, d9, None),
        (-6.4172, 0.24, 1.51977),  # 10
        (-34.2554, 0.02, None),
        (0.0, d12, None),
        (11.9362, 0.3, 1.59667),
        (2.3063, d14, None),
        (4.2276, 0.638, 1.77621),  # 15
        (11.0452, 0.215, None),
        (3.4879, 1.85, 1.48915),
        (-1.7623, 0.478, 1.93429),
        (-3.0209, 0.391, None),
        (0.0, 0.5, 1.51825),  # 20
        (0.0, 2.229, None),
        (0.0, 0.8, 1.88815),  # 22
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
lens = build(table, epd=epd, angle=76.7)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
