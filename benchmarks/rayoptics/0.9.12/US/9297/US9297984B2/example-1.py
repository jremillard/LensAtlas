"""US9297984B2/example-1: telephoto lens, 17 elements, 293.568 mm, f/4.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 293.568 / 4.06
HALF_FIELD = 2.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (132.985, 6.746, (1.48749, 70.23)),  # 1
    (833.805, 6.5, None),
    (56.824, 13.5, (1.497, 81.54)),
    (-18692.587, 0.1, None),
    (2292.831, 2.0, (1.83481, 42.71)),  # 5
    (194.055, 22.0, None),
    (58.436, 2.0, (1.79952, 42.22)),
    (31.339, 11.474, (1.43875, 94.93)),
    (-283.074, 1.6, None),
    (114.275, 6.289, (1.7552, 27.51)),  # 10
    (-67.671, 2.0, (1.91082, 35.25)),
    (130.501, 2.322, None),
    (-202.441, 1.5, (1.7859, 44.2)),
    (1233.704, 16.0, None),
    (0.0, 6.0, None),  # 15: stop
    (282.863, 2.2, (1.84666, 23.78)),
    (-124.87, 0.1, None),
    (-110.471, 0.9, (1.80139, 45.45)),
    (38.312, 25.067, None),
    (39.801, 1.0, (1.92286, 18.9)),  # 20
    (22.065, 4.963, (1.58267, 46.42)),
    (-136.632, 0.1, None),
    (0.0, 3.0, None),
    (112.013, 3.0, (1.84666, 23.78)),
    (-47.684, 0.1, None),  # 25
    (-51.871, 0.9, (1.804, 46.57)),
    (24.988, 5.044, None),
    (-37.965, 0.8, (1.6968, 55.53)),
    (77.357, 3.3, None),
    (95.0, 3.393, (1.72342, 37.95)),  # 30
    (-82.082, 0.1, None),
    (55.512, 5.5, (1.51633, 64.14)),
    (-51.01, 39.187845, None),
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
