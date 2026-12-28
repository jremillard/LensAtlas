"""US11353689B2/embodiment-2: camera lens, 15 elements, 80.04 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 80.04 / 1.95
HALF_FIELD = 19.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1000.0, 3.5, (1.738, 32.33)),  # 1
    (40.384, 12.0, (1.9165, 31.6)),
    (409.202, 0.3, None),
    (56.277, 6.189, (1.90525, 35.04)),
    (139.699, 0.3, None),  # 5
    (34.463, 7.958, (1.53775, 74.7)),
    (-1013.557, 4.0, (1.85025, 32.27)),
    (28.0, 4.002, None),
    (149.479, 5.783, (1.53775, 74.7)),
    (-42.25, 3.0, (1.6393, 44.87)),  # 10
    (-1000.0, 4.806, None),
    (0.0, 6.668, None),  # 12: stop
    (-45.455, 1.3, (1.51742, 52.43)),
    (165.54, 6.244, (1.72915, 54.68)),
    (-70.579, 0.719, None),  # 15
    (-127.007, 1.5, (1.5927, 35.31)),
    (125.479, 8.5, (1.90525, 35.04)),
    (-111.16, 0.3, None),
    (656.158, 3.53, (1.497, 81.54)),
    (-164.512, 1.192, None),  # 20
    (175.029, 13.0, (1.90525, 35.04)),
    (-33.684, 2.728, (1.6727, 32.1)),
    (143.905, 6.974, None),
    (-35.325, 2.5, (1.69895, 30.13)),
    (-67.5258, 18.7, None),  # 25
    (0.0, 1.8, (1.5168, 64.2)),
    (0.0, 0.5, None),
    (0.0, 0.06713, None),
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
