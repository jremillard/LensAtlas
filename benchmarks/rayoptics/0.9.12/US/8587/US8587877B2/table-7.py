"""US8587877B2/table-7: camera lens, 10 elements, 7.85 mm, f/2.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 7.85 / 2.95
HALF_FIELD = 44.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (48.254, 1.7, (1.6968, 55.5)),  # 1
    (14.299, 7.18, None),
    (142.5, 1.5, (1.6968, 55.5)),
    (11.257, 6.27, None),
    (-47.621, 2.9, (1.80518, 25.5)),  # 5
    (-19.391, 0.56, None),
    (-17.239, 0.8, (1.497, 81.6)),
    (750.0, 3.06, None),
    (14.505, 2.2, (1.8061, 33.3)),
    (52.423, 4.608, None),  # 10
    (0.0, 2.402, None),  # 11: stop
    (-86.523, 1.6, (1.7725, 49.6)),
    (-16.697, 0.23, None),
    (-16.036, 3.0, (1.58913, 61.3)),
    (-6.087, 1.82, (1.84666, 23.8)),  # 15
    (-14.719, 4.513, None),
    (500.0, 2.8, (1.618, 63.4)),
    (-24.06, 2.105, None),
    (106.24, 2.4, (1.5168, 64.2)),
    (-106.24, 16.168987, None),  # 20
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
