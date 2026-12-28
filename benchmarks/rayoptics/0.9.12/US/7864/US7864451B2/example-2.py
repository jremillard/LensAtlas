"""US7864451B2/example-2: telephoto lens, 15 elements, 102.76 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 102.76 / 2.92
HALF_FIELD = 11.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (123.939, 5.5, (1.72916, 54.7)),  # 1
    (-129.916, 0.15, None),
    (45.121, 5.0, (1.72916, 54.7)),
    (261.572, 1.58, None),
    (-193.606, 1.8, (1.801, 35)),  # 5
    (40.159, 0.78, None),
    (38.532, 6.0, (1.497, 81.5)),
    (-144.418, 1.31, None),
    (-309.953, 1.4, (1.72047, 34.7)),
    (29.015, 4.4, None),  # 10
    (-68.881, 1.3, (1.53172, 48.8)),
    (32.727, 4.39, (1.84666, 23.9)),
    (-783.124, 22.56, None),
    (0.0, 2.14, None),
    (0.0, 3.66, None),  # 15: stop
    (-58.005, 2.2, (1.834, 37.2)),
    (-47.059, 18.9, None),
    (109.879, 4.0, (1.618, 63.4)),
    (-76.894, 0.5, None),
    (68.986, 5.48, (1.72916, 54.7)),  # 20
    (-63.781, 2.0, (1.84666, 23.8)),
    (244.721, 3.0, None),
    (-255.687, 3.0, (1.84666, 23.9)),
    (-76.933, 1.5, (1.71999, 50.2)),
    (38.715, 6.04, None),  # 25
    (-89.278, 2.5, (1.6398, 34.5)),
    (-170.526, 0.15, None),
    (52.375, 4.0, (1.7432, 49.3)),
    (268.404, 47.33, None),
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
