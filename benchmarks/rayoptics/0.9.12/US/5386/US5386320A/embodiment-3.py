"""Zoom lens, 13 elements, 18.1 to 35 mm, f/2.8 to 3.5. RayOptics 0.9.12.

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
    1: (6.46429, 2.506, 23.034, 36.876226),
    2: (8.09677, 4.935, 9.38, 46.310783),
    3: (10.0, 1.5, 3.607, 58.251354),
}


def rows(d8, d14, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (93.0056, 4.7561, 1.83481),  # 1
        (175.9624, 0.1, None),
        (38.3566, 1.7, 1.7865),
        (20.9081, 7.6423, None),
        (39.3769, 1.7, 1.883),  # 5
        (20.4097, 2.4594, None),
        (26.3856, 2.1099, 1.56883),
        (26.2092, d8, None),
        (37.1111, 1.7, 1.6968),
        (22.0713, 3.5133, None),  # 10
        (453.9855, 1.7, 1.72916),
        (41.3121, 1.9821, None),
        (27.0662, 2.9122, 1.72151),
        (104.578, d14, None),
        (0.0, 1.0, None),  # 15
        (160.94, 2.6725, 1.651),
        (-53.9781, 0.1, None),
        (22.7165, 8.7735, 1.57444),
        (-72.5208, 1.4304, None),
        (-34.7058, 7.5001, 1.874),  # 20
        (30.1152, 1.5034, None),
        (0.0, 3.0262, 1.56907),
        (-25.3684, 0.1, None),
        (523.0739, 5.102, 1.617),
        (-17.4575, 1.2, 1.834),  # 25
        (-29.9669, d26, None),  # 26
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
lens = build(table, epd=epd, angle=51.15)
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
