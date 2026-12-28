"""US10746974B2/embodiment-2: telephoto lens, 16 elements, 294 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 294 / 2.91
HALF_FIELD = 4.21

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (144.139, 12.48, (1.48749, 70.45)),  # 1
    (-3771.86, 84.48, None),
    (56.164, 11.09, (1.437, 95.1)),
    (267.808, 1.98, None),
    (-15519.574, 1.2, (1.834, 37.16)),  # 5
    (65.249, 0.2, None),
    (55.105, 10.07, (1.437, 95.1)),
    (396.078, 7.78, None),
    (74.458, 3.45, (1.89286, 20.36)),
    (120.436, 0.15, None),  # 10
    (43.412, 1.4, (1.83481, 42.74)),
    (27.736, 10.63, (1.437, 95.1)),
    (117.105, 4.77, None),
    (0.0, 3.39, None),  # 14: stop
    (538.862, 1.2, (1.603, 65.44)),  # 15
    (44.66, 13.42, None),
    (111.499, 1.2, (1.89286, 20.36)),
    (57.899, 4.21, (1.497, 81.54)),
    (-154.116, 5.37, None),
    (98.637, 3.84, (1.85025, 30.05)),  # 20
    (-59.68, 1.2, (1.62299, 58.16)),
    (30.718, 4.16, None),
    (-47.743, 1.2, (1.7725, 49.6)),
    (96.745, 4.65, None),
    (94.086, 3.73, (1.69895, 30.13)),  # 25
    (-79.597, 15.0, None),
    (56.16, 1.2, (1.94595, 17.98)),
    (38.997, 6.67, (1.66565, 35.64)),
    (487.453, 5.25, None),
    (0.0, 2.2, (1.51633, 64.14)),  # 30
    (0.0, 50.2, None),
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
