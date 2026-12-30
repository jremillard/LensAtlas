"""Zoom lens, 13 elements, 21 to 35 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # entrance pupil diameter, d8, d14, d26
    1: (7.5, 1.688, 21.752, 36.988664),
    2: (9.67857, 3.97, 10.126, 44.580935),
    3: (12.5, 2.073, 4.533, 53.96169),
}


def rows(d8, d14, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (86.4444, 3.8, 1.883),  # 1
        (180.1639, 0.1, None),
        (46.6046, 1.7, 1.7865),
        (19.8283, 7.0361, None),
        (46.5702, 1.7, 1.863),  # 5
        (20.952, 2.313, None),
        (25.0733, 2.4115, 1.56907),
        (33.293, d8, None),
        (66.386, 1.7, 1.6968),
        (32.0205, 3.2307, None),  # 10
        (-1267.2628, 1.7, 1.755),
        (78.0329, 1.7763, None),
        (34.5004, 6.1221, 1.74),
        (170.7882, d14, None),
        (0.0, 1.0, None),  # 15
        (120.5823, 3.2337, 1.6583),
        (-56.8606, 0.1, None),
        (24.0524, 8.4569, 1.58313),
        (-485.3604, 1.7654, None),
        (-62.6992, 10.2366, 1.874),  # 20
        (27.4026, 1.5978, None),
        (107.1156, 3.39, 1.603),
        (-31.7322, 0.1, None),
        (245.6256, 5.0149, 1.60311),
        (-18.1913, 1.2, 1.834),  # 25
        (-41.4847, d26, None),  # 26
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
lens = build(table, epd=epd, angle=46.9)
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
