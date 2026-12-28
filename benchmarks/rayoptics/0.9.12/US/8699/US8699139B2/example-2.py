"""US8699139B2/example-2: telephoto lens, 17 elements, 121.655 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 45000.0
STOP = 23
EPD = 121.655 / 2.5
HALF_FIELD = 9.332

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (597.232, 9.1, (1.8061, 40.73)),  # 1
    (154.368, 12.459, None),
    (163.107, 24.317, (1.618, 63.38)),
    (-460.893, 6.896, None),
    (180.405, 8.731, (1.48749, 70.45)),  # 5
    (365.567, 108.811, None),
    (256.891, 4.909, (1.497, 81.61)),
    (59.146, 17.526, None),
    (-243.617, 4.176, (1.43875, 94.97)),
    (90.006, 0.612, None),  # 10
    (72.967, 5.925, (1.7859, 43.93)),
    (123.537, 13.481, None),
    (-62.15, 3.184, (1.62588, 35.74)),
    (349.454, 5.137, None),
    (780.092, 7.692, (1.883, 40.8)),  # 15
    (-85.542, 5.952, None),
    (-87.039, 2.783, (1.56732, 42.85)),
    (181.618, 3.682, None),
    (-1054.563, 4.04, (1.834, 37.35)),
    (-209.194, 0.2, None),  # 20
    (134.75, 5.854, (1.834, 37.35)),
    (-410.324, 2.32, None),
    (0.0, 65.722, None),  # 23: stop
    (-82.086, 4.664, (1.7859, 43.93)),
    (218.436, 3.473, None),  # 25
    (551.873, 10.148, (1.43875, 94.97)),
    (-85.171, 0.2, None),
    (133.731, 12.285, (1.497, 81.61)),
    (-129.456, 1.938, None),
    (155.119, 6.296, (1.7859, 43.93)),  # 30
    (75.092, 2.799, None),
    (82.02, 12.425, (1.497, 81.61)),
    (-360.58, 13.107, None),
    (127.98, 9.156, (1.497, 81.61)),
    (1173.103, 25.001, None),  # 35
    (0.0, 116.5, (1.5168, 64.2)),
    (0.0, 5.0, None),
    (0.0, 3.0, (1.48749, 70.45)),
    (0.0, 0.5, None),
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
out["bf"] = first_order(build(0.0)).bfl
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(HALF_FIELD))
print(json.dumps(out))
