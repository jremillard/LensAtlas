"""US7280283B1/example-6: camera lens, 6 elements, 1 mm, f/8.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 20.8169
STOP = 9
EPD = 1 / 8.88
HALF_FIELD = 36.3575

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.2914, (1.7682, 71.79)),  # 1
    (0.0, 0.2082, None),
    (2.767, 0.2082, (1.883, 40.76)),
    (0.7149, 0.1874, None),
    (0.0, 0.6245, (1.883, 40.76)),  # 5
    (0.0, 0.4413, (1.883, 40.76)),
    (0.0, 0.7619, (1.883, 40.76)),
    (0.0, 0.458, (1.883, 40.76)),
    (0.0, 0.0125, None),  # 9: stop
    (0.0, 0.3664, (1.788, 47.37)),  # 10
    (-1.3094, 0.2914, None),
    (1.4751, 0.5412, (1.883, 40.76)),
    (-2.5867, 0.2498, (1.74077, 27.79)),
    (0.8277, 0.1874, None),
    (0.0, 0.2498, (1.518, 74.6)),  # 15
    (0.0, 0.0416, None),
    (3.2145, 0.2082, (1.84666, 23.78)),
    (1.2411, 0.6245, (1.51633, 64.14)),
    (-1.4459, 0.1874, None),
    (0.0, 0.4205, (1.51633, 64.14)),  # 20
    (0.0, 0.4163, (1.6135, 50.2)),
    (0.0, 0.0, None),
]


def build(angle, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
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
