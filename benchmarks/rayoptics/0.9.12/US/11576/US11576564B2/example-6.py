"""US11576564B2/example-6: wide-angle lens, 6 elements, 1 mm, f/3.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
OBJECT_DISTANCE = 22.9341
STOP = 5
EPD = 1 / 3.04
HALF_FIELD = 80.497

ROWS = [  # radius (0 is flat), thickness, index at the e line
    (0.0, 0.5734, 1.88815),  # 1
    (1.5297, 2.4139, None),
    (-4.3408, 1.8806, 1.97189),
    (-5.0674, 0.344, None),
    (0.0, 0.0688, None),  # 5: stop
    (0.0, 0.0, None),
    (10.0719, 2.0182, 1.70442),
    (-5.3424, 0.2225, None),
    (0.0, 0.9174, 1.49557),
    (0.0, 0.2293, None),  # 10
    (8.1047, 1.5753, 1.77621),
    (-2.5801, 0.688, 1.97189),
    (-18.6603, 0.6026, None),
    (3.0319, 2.9814, 1.51825),
    (0.0, 0.0229, 1.515),  # 15
    (0.0, 0.8027, 1.507),
    (0.0, 0.003449, None),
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
