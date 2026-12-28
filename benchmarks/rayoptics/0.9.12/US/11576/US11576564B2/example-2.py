"""US11576564B2/example-2: wide-angle lens, 6 elements, 1 mm, f/3.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
OBJECT_DISTANCE = 23.3425
STOP = 7
EPD = 1 / 3.05
HALF_FIELD = 80.276

ROWS = [  # radius (0 is flat), thickness, index at the e line
    (0.0, 0.5836, 1.88815),  # 1
    (1.699, 1.1513, None),
    (-3.99, 1.8086, 1.93429),
    (-4.6051, 1.2726, None),
    (0.0, 0.9337, 1.49557),  # 5
    (0.0, 1.2726, None),
    (0.0, 0.07, None),  # 7: stop
    (0.0, 0.0, None),
    (9.1795, 1.9518, 1.80642),
    (-7.3019, 0.9682, None),  # 10
    (7.059, 1.6605, 1.73234),
    (-3.1987, 0.7417, 1.97189),
    (-23.4257, 0.6491, None),
    (2.9461, 2.5677, 1.51825),
    (0.0, 0.0233, 1.515),  # 15
    (0.0, 0.817, 1.507),
    (0.0, 0.013442, None),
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
