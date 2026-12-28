"""US11150462B2/example-2: zoom lens, 7 elements, 1.039 to 1.079 mm, f/2.99 to 3.11. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, object distance, d9, d11, d19
    1: (1.039, 2.99, 71.8, 27.3, 0.033, 1.3, -0.003697),
    2: (1.079, 3.11, None, 8.97, 0.766, 0.567, -0.005681),
}


def rows(d9, d11, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index at the e line."""
    return [
        (0.0, 0.39, 1.88815),  # 1
        (1.373, 1.087, None),
        (0.0, 0.624, 1.49557),
        (0.0, 0.46, None),
        (-4.977, 2.941, 1.93429),  # 5
        (-5.193, 0.051, None),
        (6.099, 1.044, 1.48915),
        (-5.065, 0.3, None),
        (0.0, d9, None),  # 9: stop
        (3.819, 0.468, 1.73429),  # 10
        (2.708, d11, None),
        (3.53, 1.643, 1.73234),
        (-2.928, 0.5, 1.93429),
        (-22.619, 0.6, None),
        (0.0, 0.5, 1.51825),  # 15
        (0.0, 0.78, None),
        (2.808, 1.5, 1.51825),
        (0.0, 0.55, 1.56606),
        (0.0, d19, None),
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
