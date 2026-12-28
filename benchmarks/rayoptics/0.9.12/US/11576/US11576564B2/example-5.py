"""US11576564B2/example-5: wide-angle lens, 6 elements, 1 mm, f/3.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
OBJECT_DISTANCE = 23.0995
STOP = 7
EPD = 1 / 3.05
HALF_FIELD = 80.497

ROWS = [  # radius (0 is flat), thickness, index at the e line
    (0.0, 0.5775, 1.88815),  # 1
    (1.5407, 1.9851, None),
    (-4.6318, 1.7556, 1.97189),
    (-4.913, 0.3465, None),
    (0.0, 0.924, 1.49557),  # 5
    (0.0, 0.0693, None),
    (0.0, 0.462, None),  # 7: stop
    (9.7958, 1.9866, 1.70442),
    (-5.2719, 0.6484, None),
    (7.8333, 1.5246, 1.75844),  # 10
    (-2.7875, 0.693, 1.97189),
    (-26.3095, 0.6087, None),
    (3.1277, 3.0029, 1.51825),
    (0.0, 0.0231, 1.515),
    (0.0, 0.8085, 1.507),  # 15
    (0.0, 0.002572, None),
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
