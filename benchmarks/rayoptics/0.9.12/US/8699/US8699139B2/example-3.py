"""US8699139B2/example-3: telephoto lens, 17 elements, 121.169 mm, f/2.5. RayOptics 0.9.12.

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
EPD = 121.169 / 2.5
HALF_FIELD = 9.37

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (586.124, 9.097, (1.80611, 40.73)),  # 1
    (159.706, 30.808, None),
    (176.143, 24.748, (1.497, 81.6)),
    (-420.711, 6.801, None),
    (182.734, 13.079, (1.56384, 60.82)),  # 5
    (1105.955, 99.206, None),
    (256.321, 3.009, (1.497, 81.6)),
    (55.92, 17.391, None),
    (-318.564, 4.091, (1.497, 81.6)),
    (91.114, 2.656, None),  # 10
    (72.153, 6.003, (1.7859, 43.93)),
    (138.082, 13.896, None),
    (-82.586, 3.0, (1.497, 81.6)),
    (-592.229, 3.354, None),
    (-383.018, 3.989, (1.80611, 40.73)),  # 15
    (-143.091, 4.359, None),
    (-80.437, 3.0, (1.6727, 32.17)),
    (234.192, 22.038, None),
    (1228.609, 6.0, (1.834, 37.34)),
    (-138.589, 2.5, None),  # 20
    (210.846, 5.813, (1.834, 37.34)),
    (-603.364, 0.324, None),
    (0.0, 65.629, None),  # 23: stop
    (-107.928, 5.0, (1.7859, 43.93)),
    (139.102, 2.256, None),  # 25
    (138.783, 10.6, (1.497, 81.6)),
    (-105.539, 0.851, None),
    (119.023, 12.666, (1.497, 81.6)),
    (-211.197, 1.492, None),
    (359.404, 4.5, (1.7859, 43.93)),  # 30
    (74.919, 3.837, None),
    (85.099, 13.0, (1.497, 81.6)),
    (-264.567, 57.669, None),
    (114.213, 10.0, (1.497, 81.6)),
    (0.0, 22.003, None),  # 35
    (0.0, 116.5, (1.5168, 64.19)),
    (0.0, 5.0, None),
    (0.0, 3.0, (1.48749, 70.44)),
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
