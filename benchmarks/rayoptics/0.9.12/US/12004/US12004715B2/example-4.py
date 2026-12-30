"""Endoscope objective, 10 elements, 0.937 mm, f/3.15, two focus positions. RayOptics 0.9.12.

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
    1: (0.0936801, 0.2036, 0.02, 1.7759),
    2: (0.102383, 0.3402, 0.526, 1.1333),
}


def rows(d9, d11, d14):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.38, 1.88815),  # 1
        (1.2649, 1.323, None),
        (-3.4997, 0.797, 1.51825),
        (-1.6811, 0.126, None),
        (-1.9395, 0.542, 1.72733),  # 5
        (19.3591, 1.036, 1.77621),
        (-2.5749, 0.02, None),
        (2.6839, 0.718, 1.59667),
        (-10.7355, d9, None),
        (-3.7069, 0.286, 1.75453),  # 10
        (-9.7789, d11, None),
        (0.0, 0.02, None),
        (2.9773, 0.285, 1.73429),
        (1.7166, d14, None),
        (5.7655, 0.76, 1.77621),  # 15
        (-3.1662, 0.032, None),
        (6.5961, 1.054, 1.69979),
        (-1.7956, 0.478, 1.97189),
        (-35.2137, 0.157, None),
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
lens = build(table, epd=epd, angle=77.65)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
