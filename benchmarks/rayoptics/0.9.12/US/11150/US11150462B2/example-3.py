"""US11150462B2/example-3: zoom lens, 8 elements, 1.014 to 1.038 mm, f/2.95 to 3.04. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, object distance, d10, d12, d18
    1: (1.014, 2.95, 72.5, 27.3, 0.033, 1.158, 0.007653),
    2: (1.038, 3.04, None, 8.95, 0.614, 0.577, 0.007646),
}


def rows(d10, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index at the e line."""
    return [
        (0.0, 0.374, 1.88815),  # 1
        (1.415, 0.872, None),
        (0.0, 0.624, 1.49557),
        (0.0, 0.418, None),
        (-3.206, 0.484, 1.51825),  # 5
        (0.0, 2.462, 1.88815),
        (-3.748, 0.052, None),
        (3.608, 0.796, 1.48915),
        (0.0, 0.296, None),
        (0.0, d10, None),  # 10: stop
        (3.292, 0.468, 1.80642),
        (2.384, d12, None),
        (4.293, 1.42, 1.77621),
        (-1.744, 0.499, 1.93429),
        (-4.691, 0.936, None),  # 15
        (8.017, 1.4, 1.51825),
        (0.0, 0.56, 1.51825),
        (0.0, d18, None),
    ]


def build(table, epd, angle, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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
for position, (focal, f_number, angle, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    if angle:
        out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
