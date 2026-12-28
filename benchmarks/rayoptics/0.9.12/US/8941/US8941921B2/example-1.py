"""US8941921B2/example-1: telephoto lens, 15 elements, 132.9 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 132.9 / 1.8
HALF_FIELD = 9.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (218.5583, 7.0, (1.618, 63.37)),  # 1
    (-540.2614, 0.2, None),
    (103.9713, 7.0, (1.618, 63.37)),
    (438.0518, 0.2, None),
    (70.4602, 12.0, (1.49782, 82.51)),  # 5
    (-296.9672, 3.0, (1.834807, 42.72)),
    (138.0366, 9.005, None),
    (62.1858, 2.5, (1.800999, 34.96)),
    (38.2633, 12.0, (1.49782, 82.51)),
    (-456.2726, 3.0, None),  # 10
    (-496.4748, 2.5, (1.58313, 59.39)),
    (45.5419, 4.281, None),
    (357.564, 4.0, (1.84666, 23.78)),
    (-110.4606, 2.0, (1.658441, 50.89)),
    (46.8715, 15.123, None),  # 15
    (0.0, 2.0, None),  # 16: stop
    (173.9463, 2.0, (1.72825, 28.46)),
    (35.3526, 7.5, (1.834807, 42.72)),
    (-111.2682, 2.0, None),
    (-166.6361, 4.0, (1.84666, 23.78)),  # 20
    (-42.0037, 1.5, (1.667551, 41.96)),
    (44.0612, 7.964, None),
    (55.3579, 7.5, (1.834807, 42.72)),
    (-50.6631, 2.0, (1.84666, 23.78)),
    (-1557.1808, 42.226665, None),  # 25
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
