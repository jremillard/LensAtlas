"""US12601898B2/example-6: telephoto lens, 13 elements, 145.68 mm, f/8.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 145.68 / 8.25
HALF_FIELD = 10.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (53.6674, 1.512, (1.91082, 35.25)),  # 1
    (125.3378, 0.1004, None),
    (19.9202, 3.7965, (1.497, 81.54)),
    (149.677, 1.198, None),
    (-53.9042, 1.5005, (1.713, 53.83)),  # 5
    (69.3397, 2.5628, (1.53172, 48.85)),
    (-41.9773, 0.1005, None),
    (40.1036, 1.5005, (1.91082, 35.25)),
    (13.5963, 3.2522, (1.497, 81.54)),
    (139.0641, 1.5, None),  # 10
    (0.0, 2.1894, None),  # 11: stop
    (32.4925, 4.7497, (1.61309, 60.61)),
    (20.5761, 9.2795, None),
    (-87.976, 2.2027, (1.8061, 33.27)),
    (-10.0417, 1.5003, (1.816, 46.55)),  # 15
    (29.5183, 1.8977, None),
    (25.3837, 3.8321, (1.59551, 39.23)),
    (-16.6772, 1.5001, (1.6968, 56.2)),
    (44.0247, 7.565, None),
    (48.0163, 5.0804, (1.64769, 33.84)),  # 20
    (-43.8702, 3.9767, None),
    (-29.9832, 1.4005, (1.94595, 17.98)),
    (-73.7262, 34.1033, None),
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 0.098924, None),  # 25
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
