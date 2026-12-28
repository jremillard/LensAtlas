"""US11484187B2/example-7: zoom lens, 9 elements, 0.96 to 1.05 mm, f/5.64 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, object distance, d7, d12
    1: (0.96, 5.64, 54.75, 11.5, 0.28, 0.581),
    2: (1.05, 5.9, 41.55, 2.9, 0.551, 0.31),
}


def rows(d7, d12):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index at the e line."""
    return [
        (0.0, 0.3, 1.77066),  # 1
        (0.6146, 0.602, None),
        (-3.3604, 0.313, 1.9343),
        (0.0, 0.5, 1.80811),
        (-1.5548, 0.05, None),  # 5
        (5.7019, 0.7, 1.82017),
        (-2.0235, d7, None),
        (-19.7784, 0.385, 2.01169),
        (0.0, 0.0, None),
        (0.0, 0.03, None),  # 10: stop
        (0.0, 0.473, 2.01169),
        (1.7147, d12, None),
        (0.0, 0.5, 1.73234),
        (-2.9114, 0.06, None),
        (1.5213, 0.9, 1.73234),  # 15
        (-1.6229, 0.3, 2.01169),
        (0.0, 0.1, None),
        (0.0, 0.3, 1.523),
        (0.0, 0.3, None),
        (0.0, 0.6, 1.51825),  # 20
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
