"""Zoom lens, 21 elements, 123.5 to 592.46 mm, f/4.9 to 6.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 28

POSITIONS = {  # entrance pupil diameter, d5, d18, d28, d33, d38, d40
    1: (25.2041, 30.404, 33.465, 30.133, 14.688, 54.774, 1.006183),
    2: (43.8596, 89.736, 28.444, 16.798, 8.887, 78.931, 1.005963),
    3: (91.1477, 125.249, 3.5, 22.956, 1.998, 104.606, 1.005944),
}


def rows(d5, d18, d28, d33, d38, d40):
    """Surfaces 1 to 40: radius (0 is flat), thickness, index."""
    return [
        (256.694, 3.0, 1.8061),  # 1
        (125.679, 11.8, 1.437),
        (-4747.869, 0.15, None),
        (129.531, 9.8, 1.497),
        (-11397.768, d5, None),  # 5
        (38.561, 2.0, 1.74),
        (34.469, 18.253, None),
        (-196.027, 1.0, 1.804),
        (57.373, 2.0, None),
        (58.556, 3.0, 1.85478),  # 10
        (143.549, 6.092, None),
        (114.81, 5.0, 1.51823),
        (-108.788, 2.5, None),
        (-200.219, 1.5, 1.6968),
        (200.501, 11.683, None),  # 15
        (-118.932, 1.5, 1.734),
        (50.246, 2.933, 1.85),
        (139.434, d18, None),
        (311.008, 3.873, 1.673),
        (-123.779, 0.15, None),  # 20
        (81.967, 5.0, 1.497),
        (-61.169, 1.0, 1.95375),
        (-227.665, 0.15, None),
        (38.264, 4.206, 1.6134),
        (86.675, 2.455, None),  # 25
        (59.317, 1.0, 1.72151),
        (34.907, 5.761, None),
        (0.0, d28, None),
        (75.972, 1.0, 2.0509),
        (38.297, 4.15, 1.51742),  # 30
        (-107.567, 0.15, None),
        (55.288, 3.57, 1.697),
        (707.173, d33, None),
        (86.247, 2.0, 1.85478),
        (-238.208, 1.0, 1.72916),  # 35
        (30.459, 8.33, None),
        (-76.981, 1.0, 1.72916),
        (-2401.229, d38, None),
        (0.0, 1.5, 1.51633),
        (0.0, d40, None),  # 40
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
lens = build(table, epd=epd, angle=9.7)
out["ih"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
