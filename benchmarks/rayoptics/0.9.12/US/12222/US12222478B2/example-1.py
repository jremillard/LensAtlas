"""US12222478B2/example-1: telephoto lens, 14 elements, 101.836 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 101.836 / 1.45
HALF_FIELD = 11.929

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (196.2322, 5.196, (1.59349, 67)),  # 1
    (2286.1815, 0.1, None),
    (106.1131, 8.799, (1.49782, 82.57)),
    (-590.5812, 0.1, None),
    (69.8793, 12.053, (1.49782, 82.57)),  # 5
    (-214.2463, 3.5, (1.72047, 34.71)),
    (180.9613, 7.73, None),
    (-154.4937, 4.0, (1.6594, 26.87)),
    (-81.0152, 2.5, (1.48749, 70.32)),
    (47.8415, 16.973, None),  # 10
    (60.7242, 7.163, (2.001, 29.13)),
    (-460.3383, 0.1, None),
    (208.4116, 7.434, (1.6524, 55.27)),
    (-53.4087, 1.8, (1.69895, 30.13)),
    (29.0458, 5.561, None),  # 15
    (0.0, 1.6, None),  # 16: stop
    (147.6794, 6.054, (1.59319, 67.9)),
    (-46.4486, 0.1, None),
    (-46.8596, 1.6, (1.72047, 34.71)),
    (25.2268, 8.064, (1.7725, 49.62)),  # 20
    (-295.7416, 2.754, None),
    (-48.0556, 1.8, (1.58144, 40.98)),
    (109.5213, 5.418, (2.001, 29.13)),
    (-58.1271, 40.419886, None),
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
