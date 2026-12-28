"""US11576564B2/example-9: wide-angle lens, 6 elements, 1 mm, f/2.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
OBJECT_DISTANCE = 23.3989
STOP = 7
EPD = 1 / 2.97
HALF_FIELD = 80.5

ROWS = [  # radius (0 is flat), thickness, index at the e line
    (0.0, 0.585, 1.88815),  # 1
    (1.6086, 1.9487, None),
    (-5.822, 1.7783, 1.97189),
    (-4.0591, 0.351, None),
    (0.0, 0.936, 1.49557),  # 5
    (0.0, 0.0702, None),
    (0.0, 0.688, None),  # 7: stop
    (-8.0396, 1.8251, 1.88815),
    (-3.7979, 0.1048, None),
    (5.8883, 1.5675, 1.73234),  # 10
    (-3.8606, 0.702, 1.97189),
    (0.0, 0.6375, None),
    (3.1724, 2.9249, 1.51825),
    (0.0, 0.0234, 1.515),
    (0.0, 0.819, 1.507),  # 15
    (0.0, 0.005735, None),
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
