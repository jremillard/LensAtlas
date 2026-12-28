"""US8699139B2/example-9: camera lens, 17 elements, 57.378 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 45000.0
STOP = 19
EPD = 57.378 / 2.5
HALF_FIELD = 19.216

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (706.051, 11.2, (1.5168, 64.19)),  # 1
    (-904.832, 0.1, None),
    (197.289, 5.4, (1.497, 81.6)),
    (57.786, 15.0, None),
    (601.406, 4.5, (1.497, 81.6)),  # 5
    (81.135, 13.381, None),
    (-188.618, 5.0, (1.497, 81.6)),
    (182.996, 41.675, None),
    (20989.467, 4.0, (1.64769, 33.84)),
    (125.006, 2.56, None),  # 10
    (130.05, 15.0, (1.63854, 55.44)),
    (-111.579, 53.438, None),
    (-94.505, 3.8, (1.63854, 55.44)),
    (167.256, 3.496, None),
    (224.553, 10.641, (1.497, 81.6)),  # 15
    (-129.366, 1.811, None),
    (252.953, 12.0, (1.497, 81.6)),
    (-108.487, 94.453, None),
    (0.0, 4.5, None),  # 19: stop
    (-246.821, 5.0, (1.497, 81.6)),  # 20
    (94.905, 3.173, None),
    (91.857, 11.593, (1.80611, 40.73)),
    (-1368.739, 64.133, None),
    (-67.995, 3.7, (1.883, 40.8)),
    (165.718, 2.109, None),  # 25
    (153.074, 10.135, (1.497, 81.6)),
    (-105.856, 0.3, None),
    (169.156, 12.0, (1.497, 81.6)),
    (-99.856, 0.3, None),
    (286.174, 3.5, (1.8042, 46.5)),  # 30
    (71.348, 4.452, None),
    (85.509, 12.0, (1.497, 81.6)),
    (-244.577, 1.0, None),
    (134.833, 8.951, (1.497, 81.6)),
    (-291.926, 19.466, None),  # 35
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
