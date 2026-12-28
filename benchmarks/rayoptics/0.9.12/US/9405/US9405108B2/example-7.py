"""US9405108B2/example-7: camera lens, 14 elements, 10 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 10 / 2.5
HALF_FIELD = 24.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (57.1672, 2.57, (1.63854, 55.38)),  # 1
    (-119.3632, 1.522, None),
    (28.2685, 1.054, (1.7725, 49.6)),
    (13.3522, 3.773, None),
    (-22.6907, 0.851, (1.80518, 25.42)),  # 5
    (30.2483, 5.724, None),
    (-16.7245, 0.871, (1.63854, 55.38)),
    (-72.0209, 2.441, (1.738, 32.26)),
    (-16.5806, 12.639, None),
    (40.8653, 2.529, (1.72047, 34.71)),  # 10
    (-40.8653, 0.13, None),
    (-35.7758, 0.758, (1.62004, 36.26)),
    (-100.5522, 30.119, None),
    (33.8872, 2.758, (1.497, 81.54)),
    (-50.95, 0.794, None),  # 15
    (0.0, 1.986, None),  # 16: stop
    (-20.9424, 1.162, (1.51742, 52.43)),
    (16.4127, 0.583, None),
    (56.7932, 3.028, (1.48749, 70.23)),
    (-8.262, 0.021, None),  # 20
    (-8.1912, 1.196, (1.788, 47.37)),
    (43.9783, 3.875, (1.497, 81.54)),
    (-17.3897, 0.081, None),
    (77.6965, 4.212, (1.497, 81.54)),
    (-15.0184, 0.475, None),  # 25
    (43.2833, 1.986, (1.497, 81.54)),
    (-57.6954, 7.164, None),
    (0.0, 27.804, (1.51633, 64.14)),
    (0.0, 1.192, (1.50847, 61.19)),
    (0.0, 0.001507, None),  # 30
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
