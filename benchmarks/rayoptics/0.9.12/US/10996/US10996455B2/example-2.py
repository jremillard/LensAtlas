"""US10996455B2/example-2: zoom lens, 9 elements, 1.015 to 1.184 mm, f/3.73 to 4.04. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, object distance, d7, d9, d10, d13
    1: (1.015, 3.725, 79.15, 26.2, 0.5128, 0.1868, 0.3714, 0.6258),
    2: (1.184, 4.042, None, 5.25, 0.1576, 0.542, 0.6516, 0.3456),
}


def rows(d7, d9, d10, d13):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index at the e line."""
    return [
        (0.0, 0.383, 1.88815),  # 1
        (1.3878, 1.099, None),
        (0.0, 0.638, 1.49557),
        (0.0, 0.6, None),
        (-6.5257, 1.542, 1.77621),  # 5
        (-2.003, 0.45, 1.59911),
        (-5.8083, d7, None),
        (3.3916, 0.718, 1.59667),
        (-8.4609, d9, None),
        (0.0, d10, None),  # 10: stop
        (-7.1747, 0.44, 1.70442),
        (2.3594, 0.473, 1.48915),
        (4.8045, d13, None),
        (4.8345, 0.718, 1.77621),
        (-7.9744, 0.032, None),  # 15
        (5.5772, 1.358, 1.69979),
        (-2.4477, 0.478, 1.93429),
        (-6.2241, 0.964, None),
        (0.0, 1.45, 1.51825),
        (0.0, 0.56, 1.51825),  # 20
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


# RayOptics gives the rear focal length. The image is in glass: divide by its index to get 1 / power.
out = {}
for position, (focal, f_number, angle, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl / 1.51825
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    if angle:
        out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
