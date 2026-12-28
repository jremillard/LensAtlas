"""US8699139B2/example-11: camera lens, 17 elements, 48.278 mm, f/2.5. RayOptics 0.9.12.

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
EPD = 48.278 / 2.5
HALF_FIELD = 22.501

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (317.814, 11.2, (1.5168, 64.19)),  # 1
    (15551.605, 6.617, None),
    (193.793, 5.4, (1.497, 81.6)),
    (64.65, 17.135, None),
    (652.169, 4.5, (1.497, 81.6)),  # 5
    (67.05, 30.905, None),
    (-293.508, 5.0, (1.497, 81.6)),
    (197.781, 48.456, None),
    (-1422.296, 4.0, (1.64769, 33.84)),
    (147.107, 2.599, None),  # 10
    (148.239, 14.988, (1.63854, 55.44)),
    (-112.871, 28.552, None),
    (-132.162, 3.8, (1.63854, 55.44)),
    (179.946, 8.151, None),
    (266.516, 12.0, (1.497, 81.6)),  # 15
    (-205.666, 2.113, None),
    (291.013, 8.848, (1.497, 81.6)),
    (-133.083, 94.077, None),
    (0.0, 4.5, None),  # 19: stop
    (-148.387, 5.0, (1.497, 81.6)),  # 20
    (121.964, 7.226, None),
    (103.853, 13.362, (1.80611, 40.73)),
    (-442.381, 60.662, None),
    (-59.834, 3.7, (1.883, 40.8)),
    (252.894, 2.196, None),  # 25
    (225.122, 11.645, (1.497, 81.6)),
    (-83.509, 0.3, None),
    (182.217, 12.0, (1.497, 81.6)),
    (-94.293, 0.3, None),
    (269.442, 3.5, (1.8042, 46.5)),  # 30
    (67.356, 2.902, None),
    (74.603, 12.0, (1.497, 81.6)),
    (-178.972, 1.0, None),
    (124.785, 7.376, (1.497, 81.6)),
    (-4268.611, 19.08, None),  # 35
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
