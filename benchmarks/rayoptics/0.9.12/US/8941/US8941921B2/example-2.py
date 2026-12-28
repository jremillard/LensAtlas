"""US8941921B2/example-2: telephoto lens, 15 elements, 132.3 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 132.3 / 1.8
HALF_FIELD = 9.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (187.7777, 7.0, (1.618, 63.37)),  # 1
    (-496.3475, 0.2, None),
    (103.035, 7.0, (1.618, 63.37)),
    (361.8571, 0.2, None),
    (73.1998, 12.0, (1.49782, 82.51)),  # 5
    (-276.4051, 3.0, (1.834807, 42.72)),
    (139.3412, 8.016, None),
    (82.008, 2.5, (1.60342, 38.01)),
    (36.2666, 12.0, (1.49782, 82.51)),
    (-432.9076, 3.0, None),  # 10
    (-322.8976, 2.5, (1.57957, 53.71)),
    (46.9288, 5.14, None),
    (-1251.6819, 4.0, (1.84666, 23.78)),
    (-88.6342, 2.0, (1.5168, 64.11)),
    (46.3513, 15.826, None),  # 15
    (0.0, 2.0, None),  # 16: stop
    (100.2261, 2.0, (1.6727, 32.11)),
    (35.6468, 7.5, (1.729157, 54.66)),
    (-100.6435, 2.0, None),
    (-149.036, 4.0, (1.84666, 23.78)),  # 20
    (-46.1845, 1.5, (1.62374, 47.05)),
    (41.744, 8.298, None),
    (51.6961, 7.0, (1.729157, 54.66)),
    (-53.1754, 2.0, (1.72825, 28.46)),
    (3202.3299, 41.818328, None),  # 25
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
