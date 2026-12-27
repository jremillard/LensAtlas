"""US7924510B2/example-12: camera lens, 6 elements, 5.72 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 5.72 / 2
HALF_FIELD = 27.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-45.5, 0.64934, (1.5168, 64.2)),  # 1
    (5.315, 2.1325, None),
    (-15.3375, 3.99934, (1.80518, 25.4)),
    (-11.5509, 3.9993, None),
    (7.744, 3.63714, (1.713, 53.9)),  # 5
    (-12.7625, 0.1, None),
    (0.0, 0.70057, None),  # 7: stop
    (-8.3902, 2.39743, (1.80518, 25.4)),
    (8.3902, 0.52737, None),
    (-142.207, 1.65159, (1.713, 53.9)),  # 10
    (-8.9239, 0.10022, None),
    (9.1305, 3.99965, (1.713, 53.9)),
    (-46.9713, 6.459337, None),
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
