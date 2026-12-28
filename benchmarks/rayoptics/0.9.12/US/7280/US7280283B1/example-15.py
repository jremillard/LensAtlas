"""US7280283B1/example-15: camera lens, 6 elements, 1 mm, f/9.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 13.7201
STOP = 7
EPD = 1 / 9.28
HALF_FIELD = 33.9725

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.2744, (1.7682, 71.79)),  # 1
    (0.0, 0.196, None),
    (1.99, 0.196, (1.883, 40.76)),
    (0.6323, 0.1646, None),
    (0.0, 0.0118, None),  # 5
    (0.0, 2.156, (1.883, 40.76)),
    (0.0, 0.0118, None),  # 7: stop
    (0.0, 0.2413, (1.72916, 54.68)),
    (-1.1327, 0.2744, None),
    (1.3801, 0.5096, (1.883, 40.76)),  # 10
    (-2.7705, 0.2352, (1.74077, 27.79)),
    (0.7895, 0.1764, None),
    (0.0, 0.2352, (1.518, 74.6)),
    (0.0, 0.0392, None),
    (3.2999, 0.196, (1.92286, 18.9)),  # 15
    (1.5997, 0.588, (1.51633, 64.14)),
    (-1.7023, 0.1764, None),
    (0.0, 0.3959, (1.51633, 64.14)),
    (0.0, 0.392, (1.6135, 50.2)),
    (0.0, 0.0021, None),  # 20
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
