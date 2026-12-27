"""US8498065B2/example-7: camera lens, 9 elements, 51.6 mm, f/1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 51.6 / 1.25
HALF_FIELD = 23.29

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (81.4768, 5.0, (1.804, 46.57)),  # 1
    (-2838.8241, 0.3, None),
    (33.1597, 7.0, (1.9503, 29.42)),
    (60.4403, 1.4, None),
    (95.328, 2.0, (1.761821, 26.52)),  # 5
    (23.0471, 11.3, None),
    (0.0, 7.0, None),  # 7: stop
    (-26.4313, 1.6, (1.805181, 25.42)),
    (-125.7273, 4.6, (1.804, 46.57)),
    (-32.7268, 2.7, None),  # 10
    (-23.4449, 1.7, (1.805181, 25.42)),
    (-64.8415, 5.0, (1.882997, 40.76)),
    (-31.7094, 0.1, None),
    (-187.549, 4.2, (1.882997, 40.76)),
    (-47.396, 0.1, None),  # 15
    (79.1117, 3.8, (1.804, 46.57)),
    (-1019.1299, 37.979445, None),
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
