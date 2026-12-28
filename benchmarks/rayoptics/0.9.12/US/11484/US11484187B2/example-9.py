"""US11484187B2/example-9: zoom lens, 9 elements, 0.99 to 1.08 mm, f/5.48 to 5.67. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, object distance, d8, d14
    1: (0.99, 5.48, 55.25, 12.0, 0.26, 0.62),
    2: (1.08, 5.67, 40.2, 2.85, 0.602, 0.278),
}


def rows(d8, d14):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index at the e line."""
    return [
        (0.0, 0.3, 1.77066),  # 1
        (0.7129, 0.518, None),
        (0.0, 0.3, 1.523),
        (0.0, 0.11, None),
        (-2.2813, 0.52, 1.51825),  # 5
        (-1.5684, 0.08, None),
        (2.1863, 0.719, 1.69979),
        (-2.1826, d8, None),
        (-7.1754, 0.31, 1.88815),
        (-9.7269, 0.03, None),  # 10
        (0.0, 0.0, None),  # 11: stop
        (11.6454, 0.4, 1.77621),
        (-4.0836, 0.325, 2.01169),
        (1.8826, d14, None),
        (5.7087, 0.48, 1.88815),  # 15
        (-6.6163, 0.08, None),
        (1.5481, 0.93, 1.73234),
        (-2.0839, 0.3, 2.01169),
        (13.7216, 0.45, None),
        (0.0, 0.4, 1.51825),  # 20
        (0.0, 0.02, 1.515),
        (0.0, 0.5, 1.6135),
        (0.0, 0.0, None),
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
    lens = build(table, focal / f_number, angle, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
