"""US7924510B2/example-5: camera lens, 6 elements, 5.74 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 5.74 / 1.5
HALF_FIELD = 27.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-38.3127, 0.69239, (1.7725, 49.6)),  # 1
    (7.6229, 2.16278, None),
    (-153.37, 1.99148, (1.80518, 25.4)),
    (-11.6022, 2.47553, None),
    (5.8999, 3.84864, (1.713, 53.9)),  # 5
    (-19.3771, 0.4761, None),
    (0.0, 0.53241, None),  # 7: stop
    (-7.3684, 0.60097, (1.92286, 18.9)),
    (7.0012, 0.76968, None),
    (-47.7122, 2.50915, (1.83481, 42.7)),  # 10
    (-6.9147, 0.1, None),
    (7.2536, 2.50396, (1.83481, 42.7)),
    (76.0766, 4.69913, None),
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
