"""US11480774B2/example-5: camera lens, 12 elements, 70.5 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 70.5 / 2.06
HALF_FIELD = 17.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (160.786, 3.28, (1.618, 63.4)),  # 1
    (-246.681, 0.44, None),
    (47.383, 2.54, (1.618, 63.4)),
    (73.887, 10.79, None),
    (35.467, 3.79, (1.59282, 68.6)),  # 5
    (124.087, 2.75, None),
    (-111.848, 1.13, (1.64769, 33.8)),
    (34.39, 4.52, None),
    (0.0, 2.29, None),  # 9: stop
    (178.572, 1.14, (1.84666, 23.8)),  # 10
    (36.744, 4.69, (1.91082, 35.3)),
    (-68.645, 2.29, None),
    (-79.997, 1.04, (1.72047, 34.7)),
    (49.549, 0.5, None),
    (74.169, 1.92, (1.83481, 42.7)),  # 15
    (-1706.731, 2.17, None),
    (-160.149, 1.99, (1.95906, 17.5)),
    (-51.113, 1.24, None),
    (-56.641, 0.94, (1.738, 32.3)),
    (56.641, 5.67, None),  # 20
    (50.199, 9.35, (1.83481, 42.7)),
    (-55.426, 10.9, None),
    (-32.731, 1.6, (1.84666, 23.8)),
    (-91.287, 17.89, None),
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
