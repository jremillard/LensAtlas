"""US7280283B1/example-9: camera lens, 7 elements, 1 mm, f/8.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 14.8973
STOP = 6
EPD = 1 / 8.88
HALF_FIELD = 34.0185

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.2979, (1.7682, 71.79)),  # 1
    (0.0, 0.2128, None),
    (3.0953, 0.1915, (1.883, 40.76)),
    (0.9805, 0.1916, None),
    (0.0, 2.38, (1.883, 40.76)),  # 5
    (0.0, 0.0128, None),  # 6: stop
    (0.0, 0.6385, (1.72916, 54.68)),
    (-1.8937, 0.2979, None),
    (2.0182, 0.4522, (1.7725, 49.6)),
    (0.0, 0.2128, None),  # 10
    (-2.5538, 0.4256, (1.7552, 27.51)),
    (3.5902, 0.1787, None),
    (0.0, 0.5472, (1.72916, 54.68)),
    (-1.3625, 0.0851, None),
    (3.3306, 0.6342, (1.51823, 58.9)),  # 15
    (-0.7834, 0.2128, (1.71736, 29.52)),
    (-5.2313, 0.1146, None),
    (0.0, 0.681, (1.514, 75)),
    (0.0, 0.0085, (1.51, 63)),
    (0.0, 0.2128, (1.51633, 64.14)),  # 20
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
