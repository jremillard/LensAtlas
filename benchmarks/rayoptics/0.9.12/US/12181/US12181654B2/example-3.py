"""US12181654B2/example-3: zoom lens, 6 elements, 0.552 to 0.533 mm, f/4.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, object distance, d2, d4
    1: (0.552, 4.07, 63.8, 11.75, 1.013, 0.347),
    2: (0.533, 4.07, None, 3.11, 1.222, 0.138),
}


def rows(d2, d4):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index at the e line."""
    return [
        (0.0, 0.16, 1.88815),  # 1
        (0.6283, d2, None),
        (-0.9625, 0.356, 1.48915),
        (-0.9532, d4, None),
        (0.0, 0.02, None),  # 5: stop
        (2.1367, 0.89, 1.58482),
        (-2.1367, 0.18, None),
        (1.6271, 0.935, 1.49846),
        (-1.0356, 0.223, 1.97189),
        (-4.1943, 0.132, None),  # 10
        (0.0, 0.3, 1.523),
        (0.0, 0.33, None),
        (1.38, 0.67, 1.51825),
        (0.0, 0.3898, 1.507),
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
    out[f"f_{position}"] = first_order(lens).efl / 1.507
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    if angle:
        out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
