"""US8699139B2/example-7: camera lens, 17 elements, 57.368 mm, f/2.5. RayOptics 0.9.12.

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
EPD = 57.368 / 2.5
HALF_FIELD = 19.218

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (160.948, 10.5, (1.713, 53.93)),  # 1
    (596.64, 0.3, None),
    (138.371, 5.2, (1.497, 81.6)),
    (68.784, 19.413, None),
    (625.945, 4.3, (1.497, 81.6)),  # 5
    (87.138, 13.773, None),
    (-390.095, 3.8, (1.6727, 32.17)),
    (142.422, 27.156, None),
    (-252.725, 4.8, (1.5927, 35.44)),
    (180.608, 31.184, None),  # 10
    (530.682, 10.0, (1.7433, 49.22)),
    (-139.353, 27.985, None),
    (-85.625, 3.8, (1.6485, 53.03)),
    (210.378, 4.542, None),
    (2078.135, 8.5, (1.59282, 68.62)),  # 15
    (-118.471, 0.3, None),
    (170.624, 14.0, (1.497, 81.6)),
    (-106.929, 95.711, None),
    (-423.431, 3.0, (1.497, 81.6)),
    (78.951, 4.764, None),  # 20
    (84.406, 6.969, (1.702, 40.19)),
    (4965.37, 6.98, None),
    (0.0, 81.593, None),  # 23: stop
    (-71.918, 3.5, (1.883, 40.76)),
    (219.762, 2.804, None),  # 25
    (274.191, 8.882, (1.497, 81.6)),
    (-89.248, 0.3, None),
    (180.066, 10.42, (1.497, 81.6)),
    (-98.44, 0.3, None),
    (176.448, 3.2, (1.883, 40.76)),  # 30
    (75.818, 2.897, None),
    (82.717, 9.779, (1.497, 81.6)),
    (-501.238, 0.7, None),
    (131.532, 7.722, (1.497, 81.6)),
    (-385.78, 18.662, None),  # 35
    (0.0, 116.5, (1.5168, 64.19)),
    (0.0, 5.5, None),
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
