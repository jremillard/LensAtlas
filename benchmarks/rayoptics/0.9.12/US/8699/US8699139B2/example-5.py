"""US8699139B2/example-5: telephoto lens, 17 elements, 145.345 mm, f/2.5. RayOptics 0.9.12.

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
EPD = 145.345 / 2.5
HALF_FIELD = 7.832

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (704.229, 9.097, (1.80611, 40.73)),  # 1
    (173.052, 3.331, None),
    (174.326, 24.748, (1.618, 63.39)),
    (-660.394, 6.801, None),
    (162.677, 13.897, (1.497, 81.6)),  # 5
    (578.289, 113.112, None),
    (256.321, 3.0, (1.497, 81.6)),
    (63.705, 17.391, None),
    (-187.808, 4.091, (1.43875, 94.93)),
    (65.177, 12.13, None),  # 10
    (73.139, 6.003, (1.7859, 43.93)),
    (113.891, 11.09, None),
    (-140.96, 4.5, (1.62588, 35.74)),
    (666.353, 9.661, None),
    (1683.008, 7.0, (1.883, 40.8)),  # 15
    (-166.814, 4.34, None),
    (-99.373, 3.0, (1.56732, 42.84)),
    (254.815, 5.803, None),
    (2174.596, 4.246, (1.834, 37.34)),
    (-280.534, 2.5, None),  # 20
    (333.386, 5.813, (1.834, 37.34)),
    (-213.037, 1.587, None),
    (0.0, 65.629, None),  # 23: stop
    (-112.728, 4.5, (1.7859, 43.93)),
    (153.446, 2.994, None),  # 25
    (219.744, 9.867, (1.43875, 94.93)),
    (-110.548, 0.826, None),
    (119.567, 12.666, (1.497, 81.6)),
    (-163.347, 31.624, None),
    (144.719, 4.5, (1.7859, 43.93)),  # 30
    (72.687, 5.821, None),
    (82.494, 10.0, (1.497, 81.6)),
    (-342.638, 6.976, None),
    (265.343, 10.0, (1.497, 81.6)),
    (-552.865, 35.63, None),  # 35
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
