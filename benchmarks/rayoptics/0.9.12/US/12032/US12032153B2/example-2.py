"""US12032153B2/example-2: wide-angle lens, 5 elements, 1 mm, f/4.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
OBJECT_DISTANCE = 11.9
STOP = 5
EPD = 1 / 4.58
HALF_FIELD = 68.3

ROWS = [  # radius (0 is flat), thickness, index at the e line
    (0.0, 0.358, 1.88815),  # 1
    (0.8418, 1.0696, None),
    (4.3245, 1.3426, 1.88815),
    (-2.4723, 0.0448, None),
    (0.0, 0.0448, None),  # 5: stop
    (0.0, 0.5967, 1.523),
    (0.0, 0.7107, None),
    (5.0719, 1.268, 1.88815),
    (-1.3779, 0.4475, 1.97189),
    (-4.9503, 0.6742, None),  # 10
    (5.2211, 0.895, 1.51825),
    (0.0, 0.0149, 1.515),
    (0.0, 0.7459, 1.6135),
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


# RayOptics gives the rear focal length. The image is in glass: divide by its index to get 1 / power.
lens = build(HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl / 1.6135}
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(HALF_FIELD))
print(json.dumps(out))
