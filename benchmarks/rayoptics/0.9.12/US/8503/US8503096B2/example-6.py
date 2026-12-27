"""US8503096B2/example-6: camera lens, 7 elements, 26.263 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 26.263 / 1.86
HALF_FIELD = 22.9788

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (20.9096, 3.4876, (1.83481, 42.7)),  # 1
    (73.3167, 0.15, None),
    (19.6071, 1.0, (1.48749, 70.4)),
    (9.2446, 5.3859, None),
    (0.0, 5.4789, None),  # 5: stop
    (-8.7766, 0.72, (1.74463, 25.4)),
    (-133.0014, 4.3238, (1.883, 40.8)),
    (-12.7051, 0.15, None),
    (92.0218, 2.988, (1.83481, 42.7)),
    (-34.0747, 1.51, None),  # 10
    (109.1233, 0.8024, (1.69419, 27.6)),
    (19.1924, 6.6985, None),
    (30.6859, 4.1208, (1.7725, 49.6)),
    (-88.8159, 19.846721, None),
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
