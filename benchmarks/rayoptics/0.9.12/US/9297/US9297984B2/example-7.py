"""US9297984B2/example-7: telephoto lens, 12 elements, 293.998 mm, f/4.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 293.998 / 4.06
HALF_FIELD = 2.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (210.94, 7.5, (1.497, 81.54)),  # 1
    (-594.912, 0.3, None),
    (84.134, 12.0, (1.497, 81.54)),
    (-376.138, 0.5, None),
    (-435.916, 3.5, (1.883, 40.76)),  # 5
    (571.205, 43.11, None),
    (0.0, 0.0, None),  # 7: stop
    (54.718, 2.5, (1.8402, 33.38)),
    (35.511, 9.24, (1.497, 81.54)),
    (113.892, 7.0, None),  # 10
    (0.0, 3.5, None),
    (204.348, 5.98, (1.8081, 22.76)),
    (-112.102, 2.57, (1.883, 40.76)),
    (50.433, 15.0, None),
    (55.276, 5.39, (1.497, 81.54)),  # 15
    (-447.25, 2.0, None),
    (80.0, 2.0, (1.54711, 53)),
    (32.225, 4.0, (1.85818, 27.52)),
    (36.616, 5.209, None),
    (-570.008, 1.0, (1.497, 81.55)),  # 20
    (34.412, 52.046, None),
    (77.042, 4.5, (1.497, 81.55)),
    (-77.403, 34.738974, None),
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
