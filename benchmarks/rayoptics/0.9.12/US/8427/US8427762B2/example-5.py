"""US8427762B2/example-5: telephoto lens, 14 elements, 196 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 196 / 2.05
HALF_FIELD = 6.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (244.543, 5.32, (1.80809, 22.8)),  # 1
    (687.255, 11.15, None),
    (94.528, 13.49, (1.55332, 71.7)),
    (549.175, 1.57, None),
    (69.36, 16.6, (1.55332, 71.7)),  # 5
    (-1621.211, 0.24, None),
    (-1485.693, 4.1, (1.65412, 39.7)),
    (54.425, 4.0, None),
    (77.744, 3.5, (1.8061, 33.3)),
    (42.647, 13.11, (1.59282, 68.6)),  # 10
    (143.687, 7.66, None),
    (0.0, 6.71, None),  # 12: stop
    (-549.022, 4.48, (1.84666, 23.9)),
    (-213.667, 2.4, (1.51742, 52.4)),
    (54.543, 27.69, None),  # 15
    (191.78, 2.0, (1.84666, 23.9)),
    (34.12, 9.91, (1.83481, 42.7)),
    (-317.293, 2.5, None),
    (-1019.681, 8.6, (1.84666, 23.9)),
    (-35.399, 2.03, (1.8061, 33.3)),  # 20
    (62.163, 8.36, None),
    (72.771, 11.17, (1.834, 37.2)),
    (-39.474, 2.3, (1.804, 46.6)),
    (-638.374, 2.41, None),
    (0.0, 2.2, (1.51633, 64.1)),  # 25
    (0.0, 50.0, None),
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
