"""US8873160B2/example-8: telephoto lens, 13 elements, 69.07 mm, f/2.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 69.07 / 2.96
HALF_FIELD = 8.97

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (170.733, 4.5, (1.67906, 56.56)),  # 1
    (-62.309, 0.1, None),
    (55.992, 3.59, (1.66652, 57.09)),
    (-408.165, 1.3, None),
    (-63.993, 1.6, (1.84666, 23.78)),  # 5
    (230.919, 0.1, None),
    (36.352, 4.06, (1.48988, 69.97)),
    (-129.94, 4.85, None),
    (-176.369, 1.2, (1.71614, 55.14)),
    (21.573, 3.02, None),  # 10
    (-24.019, 1.2, (1.67309, 37.73)),
    (33.646, 3.07, (1.83539, 24.07)),
    (-41.833, 15.66, None),
    (0.0, 8.0, None),  # 14: stop
    (741.056, 2.96, (1.67772, 56.62)),  # 15
    (-34.053, 0.1, None),
    (69.172, 4.0, (1.60197, 60.4)),
    (-21.967, 1.2, (1.84666, 23.78)),
    (-60.245, 0.1, None),
    (78.301, 1.2, (1.729, 54.7)),  # 20
    (33.209, 17.64, None),
    (-50.168, 1.2, (1.54095, 64.77)),
    (19.947, 3.2, (1.70647, 43.25)),
    (12954.948, 16.74, None),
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
