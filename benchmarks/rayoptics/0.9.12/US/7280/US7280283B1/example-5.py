"""US7280283B1/example-5: camera lens, 7 elements, 1 mm, f/7.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 14.9395
STOP = 9
EPD = 1 / 7.92
HALF_FIELD = 34.508

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.2988, (1.7682, 71.79)),  # 1
    (0.0, 0.2134, None),
    (4.542, 0.1921, (1.883, 40.76)),
    (0.8204, 0.1921, None),
    (0.0, 0.7022, (1.883, 40.76)),  # 5
    (0.0, 0.493, (1.883, 40.76)),
    (0.0, 0.8537, (1.883, 40.76)),
    (0.0, 0.5122, (1.883, 40.76)),
    (0.0, 0.0128, None),  # 9: stop
    (0.0, 0.4695, (1.72916, 54.68)),  # 10
    (-1.7253, 0.2988, None),
    (1.6404, 0.5976, (1.883, 40.76)),
    (0.0, 0.2134, None),
    (-1.5832, 0.6701, (1.7552, 27.51)),
    (1.5832, 0.1067, None),  # 15
    (0.0, 0.5976, (1.883, 40.76)),
    (-1.6404, 0.0427, None),
    (2.4889, 0.2134, (1.84666, 23.78)),
    (1.0321, 0.636, (1.48749, 70.23)),
    (-2.8462, 0.222, None),  # 20
    (0.0, 0.6829, (1.514, 75)),
    (0.0, 0.0085, (1.51, 63)),
    (0.0, 0.2134, (1.51633, 64.14)),
    (0.0, 0.0128, None),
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
