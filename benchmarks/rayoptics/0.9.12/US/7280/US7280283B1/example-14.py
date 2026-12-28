"""US7280283B1/example-14: camera lens, 6 elements, 1 mm, f/9.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 14.0174
STOP = 7
EPD = 1 / 9.07
HALF_FIELD = 34.1525

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.2803, (1.7682, 71.79)),  # 1
    (0.0, 0.2002, None),
    (2.3752, 0.2002, (1.883, 40.76)),
    (0.6814, 0.1682, None),
    (0.0, 0.012, None),  # 5
    (0.0, 2.2027, (1.883, 40.76)),
    (0.0, 0.012, None),  # 7: stop
    (0.0, 0.2465, (1.72916, 54.68)),
    (-1.1787, 0.2803, None),
    (1.3151, 0.5206, (1.883, 40.76)),  # 10
    (-1.9499, 0.2403, (1.74077, 27.79)),
    (0.723, 0.1802, None),
    (0.0, 0.2403, (1.518, 74.6)),
    (0.0, 0.04, None),
    (3.0872, 0.2002, (1.92286, 18.9)),  # 15
    (1.0404, 0.6007, (1.51633, 64.14)),
    (-1.0701, 0.1802, None),
    (0.0, 0.4045, (1.51633, 64.14)),
    (0.0, 0.4005, (1.6135, 50.2)),
    (0.0, 0.0, None),  # 20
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
