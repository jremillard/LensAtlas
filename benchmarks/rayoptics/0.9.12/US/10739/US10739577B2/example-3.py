"""Endoscope objective, 7 elements, 0.626 mm, f/3, two focus positions. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
STOP = 9

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d9, d11
    1: (0.0626172, 0.1626, 0.6268),
    2: (0.0643452, 0.4829, 0.3065),
}


def rows(d9, d11):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.2297, 1.88815),  # 1
        (0.8041, 0.5253, None),
        (0.0, 0.3828, 1.523),
        (0.0, 0.3176, None),
        (-1.8502, 1.2432, 1.48915),  # 5
        (-1.5727, 0.0296, None),
        (1.9414, 0.4374, 1.65222),
        (0.0, 0.0191, None),
        (0.0, d9, None),
        (1.8021, 0.2871, 1.51977),  # 10
        (1.1652, d11, None),
        (2.932, 0.8614, 1.77621),
        (-1.2343, 0.2871, 1.93429),
        (0.0, 0.3254, None),
        (1.6266, 0.689, 1.70042),  # 15
        (-882.1583, 0.3437, None),
        (0.0, 0.4785, 1.51825),
        (0.0, 0.0096, 1.515),
        (0.0, 0.3349, 1.507),  # 19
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
lens = build(table, epd=epd, angle=79.4)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
lens = build(table, epd=epd, angle=70.3)
out["ih_2"] = chief_ray_height(lens)
print(json.dumps(out))
