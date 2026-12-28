"""US10228534B2/example-5: telephoto lens, 15 elements, 489.05 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 489.05 / 4.12
HALF_FIELD = 2.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (256.651, 12.3, (1.53172, 48.8)),  # 1
    (-898.293, 100.0, None),
    (123.678, 14.23, (1.43387, 95.1)),
    (-250.852, 0.3, None),
    (-236.67, 3.5, (1.738, 32.3)),  # 5
    (159.068, 1.0, None),
    (73.782, 12.65, (1.43387, 95.1)),
    (562.749, 1.0, None),
    (50.236, 3.5, (1.738, 32.3)),
    (44.936, 47.2, None),  # 10
    (81.633, 7.02, (1.80809, 22.8)),
    (-345.17, 2.0, (1.90366, 31.3)),
    (59.571, 12.67, None),
    (0.0, 24.67, None),  # 14: stop
    (72.373, 1.85, (1.90366, 31.3)),  # 15
    (70.798, 3.44, (1.53775, 74.7)),
    (618.776, 2.0, None),
    (112.273, 3.56, (1.84666, 23.8)),
    (-85.446, 1.61, (1.7725, 49.6)),
    (43.801, 3.33, None),  # 20
    (-71.87, 1.5, (1.91082, 35.3)),
    (7154.26, 12.83, None),
    (-86.248, 2.42, (1.6134, 44.3)),
    (-66.648, 20.0, None),
    (134.333, 8.24, (1.673, 38.1)),  # 25
    (-50.197, 1.8, (1.80809, 22.8)),
    (-115.724, 106.46, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
opm.update_model()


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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
