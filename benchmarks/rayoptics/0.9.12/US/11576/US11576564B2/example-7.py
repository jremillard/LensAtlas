"""US11576564B2/example-7: wide-angle lens, 6 elements, 1 mm, f/3.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
OBJECT_DISTANCE = 16.4409
STOP = 7
EPD = 1 / 3.67
HALF_FIELD = 80.974

ROWS = [  # radius (0 is flat), thickness, index at the e line
    (0.0, 0.5872, 1.88815),  # 1
    (1.5666, 1.738, None),
    (-6.0902, 1.9964, 1.97189),
    (-4.0867, 0.3523, None),
    (0.0, 0.9395, 1.49557),  # 5
    (0.0, 0.0705, None),
    (0.0, 0.5167, None),  # 7: stop
    (-7.0978, 1.6911, 1.88815),
    (-3.9153, 0.1879, None),
    (7.3867, 1.785, 1.75844),  # 10
    (-3.2436, 0.7046, 1.97189),
    (-17.1173, 0.6341, None),
    (3.1801, 3.0533, 1.51825),
    (0.0, 0.0235, 1.515),
    (0.0, 0.822, 1.507),  # 15
    (0.0, 0.004762, None),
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
