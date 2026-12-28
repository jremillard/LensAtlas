"""US10996455B2/example-1: zoom lens, 9 elements, 1.038 to 1.249 mm, f/4.2 to 4.73. RayOptics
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
    1: (1.038, 4.2, 80.25, 26.3, 0.4436, 0.1905, 0.4492, 0.6767),
    2: (1.249, 4.728, None, 4.35, 0.1823, 0.4518, 0.7865, 0.3394),
}


def rows(d7, d9, d10, d13):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index at the e line."""
    return [
        (0.0, 0.383, 1.88815),  # 1
        (1.4062, 1.093, None),
        (0.0, 0.638, 1.49557),
        (0.0, 0.606, None),
        (-215.6063, 2.049, 1.77621),  # 5
        (-1.7919, 0.447, 1.59911),
        (59.7123, d7, None),
        (2.7313, 0.717, 1.59667),
        (-7.2342, d9, None),
        (0.0, d10, None),  # 10: stop
        (-4.1724, 0.441, 1.70442),
        (2.7263, 0.478, 1.48915),
        (4.4792, d13, None),
        (5.7382, 0.638, 1.77621),
        (-7.8439, 0.032, None),  # 15
        (5.5805, 1.289, 1.69979),
        (-2.1954, 0.4785, 1.93429),
        (-4.244, 1.203, None),
        (0.0, 1.45, 1.51825),
        (0.0, 0.55, 1.88815),  # 20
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
    out[f"f_{position}"] = first_order(lens).efl / 1.88815
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    if angle:
        out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
