"""US8767320B2/table-7: wide-angle lens, 5 elements, 1.37 mm, f/8.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 16.3
STOP = 5
EPD = 1.37 / 8.1
HALF_FIELD = 62.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.717, (1.883, 40.8)),  # 1
    (1.174, 0.235, None),
    (3.842, 1.198, (1.84666, 23.8)),
    (0.0, 0.0, None),
    (0.0, 0.101, None),  # 5: stop
    (-3.119, 1.243, (1.883, 40.8)),
    (-1.344, 0.538, None),
    (0.0, 0.448, (1.92286, 18.9)),
    (2.304, 1.512, (1.816, 46.6)),
    (-3.648, 1.432, None),  # 10
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 0.0, None),
]


def build(angle, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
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


lens = build(HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(HALF_FIELD))
print(json.dumps(out))
