"""US11576564B2/example-3: wide-angle lens, 6 elements, 1 mm, f/3.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
OBJECT_DISTANCE = 22.0481
STOP = 7
EPD = 1 / 3.02
HALF_FIELD = 80.499

ROWS = [  # radius (0 is flat), thickness, index at the e line
    (0.0, 0.5802, 1.88815),  # 1
    (1.5271, 1.9077, None),
    (-5.7613, 1.2765, 1.93429),
    (-4.9162, 0.4642, None),
    (0.0, 0.9283, 1.49557),  # 5
    (0.0, 0.0696, None),
    (0.0, 0.5477, None),  # 7: stop
    (10.5798, 2.3209, 1.81264),
    (-5.6891, 0.3017, None),
    (9.075, 1.6695, 1.88815),  # 10
    (-2.4174, 0.6963, 1.97189),
    (0.0, 0.4766, None),
    (3.1332, 2.785, 1.51825),
    (0.0, 0.0232, 1.515),
    (0.0, 0.8123, 1.507),  # 15
    (0.0, 0.004969, None),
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


lens = build(HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(HALF_FIELD))
print(json.dumps(out))
