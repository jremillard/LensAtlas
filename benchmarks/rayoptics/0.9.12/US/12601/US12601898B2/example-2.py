"""US12601898B2/example-2: telephoto lens, 14 elements, 145.65 mm, f/6.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 145.65 / 6.49
HALF_FIELD = 10.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (53.1777, 1.9202, (1.91082, 35.25)),  # 1
    (133.4793, 0.1, None),
    (21.3758, 4.497, (1.497, 81.54)),
    (277.0688, 1.495, None),
    (-58.9789, 1.4996, (1.816, 46.55)),  # 5
    (107.5133, 2.7786, (1.56732, 42.82)),
    (-45.3891, 0.2471, None),
    (40.7613, 1.5916, (1.91082, 35.25)),
    (13.5126, 3.534, (1.497, 81.54)),
    (99.6724, 1.4999, None),  # 10
    (0.0, 1.5002, None),  # 11: stop
    (27.5796, 5.0088, (1.58144, 40.75)),
    (58.1176, 1.0001, (1.816, 46.55)),
    (20.3966, 10.4823, None),
    (-60.9164, 2.1212, (1.85026, 32.3)),  # 15
    (-10.5918, 1.5102, (1.816, 46.55)),
    (27.5619, 1.7036, None),
    (26.0103, 4.3893, (1.58144, 40.91)),
    (-16.5982, 1.5003, (1.72916, 54.67)),
    (69.632, 5.709, None),  # 20
    (48.3476, 6.2074, (1.62589, 35.71)),
    (-35.3985, 4.5714, None),
    (-24.7743, 1.4004, (1.94595, 17.98)),
    (-45.5303, 30.0388, None),
    (0.0, 3.2, (1.5168, 64.2)),  # 25
    (0.0, 0.077412, None),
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
