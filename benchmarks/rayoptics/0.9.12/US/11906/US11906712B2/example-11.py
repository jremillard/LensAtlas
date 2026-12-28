"""US11906712B2/example-11: wide-angle lens, 9 elements, 0.415 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 10.0
STOP = 11
EPD = 0.415 / 5
HALF_FIELD = 70.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.4, 0.45, (1.883, 40.7)),  # 1
    (1.092, 1.245, None),
    (-12.942, 0.4, (1.883, 40.7)),
    (2.024, 0.305, None),
    (0.0, 0.5, (1.883, 40.7)),  # 5
    (0.0, 2.8, (1.883, 40.7)),
    (0.0, 0.1, None),
    (2.373, 0.3, (1.883, 40.7)),
    (0.939, 0.567, (1.6989, 30.1)),
    (-3.62, 0.05, None),  # 10
    (0.0, 0.05, None),  # 11: stop
    (1.255, 0.4, (1.9229, 18.9)),
    (0.697, 0.595, (1.4387, 94.9)),
    (-1.634, 0.1, None),
    (-14.592, 0.681, (1.883, 40.7)),  # 15
    (-0.719, 0.4, (1.8052, 25.4)),
    (-19.699, 0.102, None),
    (-17.286, 0.544, (1.883, 40.7)),
    (-3.616, 0.3, None),
    (0.0, 0.3, (1.5163, 64.1)),  # 20
    (0.0, 0.03, None),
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
