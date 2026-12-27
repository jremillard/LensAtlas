"""US10139588B2/example-5: camera lens, 9 elements, 15.868 mm, f/1.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 15.868 / 1.82
HALF_FIELD = 20.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.43557, 3.7, (1.64705, 33.79)),  # 1
    (9.66138, 2.515, None),
    (0.0, 1.4, (1.59812, 61.22)),
    (20.82978, 4.059, None),
    (28.61058, 4.5, (1.93978, 34.03)),  # 5
    (-11.63886, 1.919, (1.73858, 28.07)),
    (-4336.58091, 10.0, None),
    (0.0, 0.65, None),  # 8: stop
    (12.47873, 4.4, (1.88911, 39.1)),
    (78.8648, 0.361, None),  # 10
    (0.0, 1.6, (1.62994, 35.02)),
    (9.00448, 1.775, None),
    (29.67057, 5.26, (1.56878, 62.3)),
    (-8.196, 2.0, (1.92384, 18.81)),
    (-18.05102, 2.0, None),  # 15
    (72.09957, 2.8, (2.00001, 26.98)),
    (-72.09957, 5.0, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 6.515, None),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
