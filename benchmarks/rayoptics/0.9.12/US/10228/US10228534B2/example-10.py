"""US10228534B2/example-10: telephoto lens, 15 elements, 292.52 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 292.52 / 2.9
HALF_FIELD = 4.23

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (294.571, 10.93, (1.5927, 35.3)),  # 1
    (-427.284, 50.0, None),
    (87.155, 16.09, (1.43387, 95.1)),
    (-250.471, 0.2, None),
    (-248.732, 3.3, (1.85478, 24.8)),  # 5
    (245.249, 0.3, None),
    (57.005, 12.25, (1.43387, 95.1)),
    (208.094, 0.5, None),
    (48.647, 4.5, (1.85478, 24.8)),
    (39.822, 34.21, None),  # 10
    (110.427, 4.43, (1.92286, 18.9)),
    (-234.759, 1.5, (1.91082, 35.3)),
    (45.695, 5.31, None),
    (0.0, 16.44, None),  # 14: stop
    (48.513, 6.4, (1.59522, 67.7)),  # 15
    (-47.434, 1.7, (1.72916, 54.7)),
    (-203.76, 1.99, None),
    (118.337, 4.05, (1.84666, 23.9)),
    (-53.903, 1.5, (1.7725, 49.6)),
    (34.01, 3.73, None),  # 20
    (-53.303, 1.5, (1.8061, 40.9)),
    (148.382, 15.17, None),
    (580.743, 4.75, (1.51742, 52.4)),
    (-79.778, 0.2, None),
    (79.802, 10.01, (1.65412, 39.7)),  # 25
    (-47.847, 1.8, (1.92286, 18.9)),
    (-95.313, 60.48, None),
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
