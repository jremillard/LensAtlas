"""US9297984B2/example-5: telephoto lens, 17 elements, 294.001 mm, f/4.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 294.001 / 4.13
HALF_FIELD = 2.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5625.628, 6.5, (1.48749, 70.23)),  # 1
    (-170.513, 10.239, None),
    (112.896, 11.5, (1.497, 81.54)),
    (-142.063, 0.0, None),
    (-142.063, 2.0, (1.83481, 42.71)),  # 5
    (-4106.011, 30.703, None),
    (39.797, 2.0, (1.8, 29.84)),
    (30.739, 13.0, (1.43875, 94.93)),
    (3647.532, 10.762, None),
    (0.0, 3.5, None),  # 10
    (223.808, 4.035, (1.84666, 23.78)),
    (-90.924, 2.0, (1.741, 52.64)),
    (54.535, 4.0, None),
    (0.0, 2.0, None),
    (-207.922, 1.5, (1.7725, 49.6)),  # 15
    (93.506, 3.26, None),
    (0.0, 2.0, None),  # 17: stop
    (-89.208, 2.272, (1.84666, 23.78)),
    (-44.367, 0.1, None),
    (-60.388, 0.9, (1.603, 65.44)),  # 20
    (45.487, 5.0, None),
    (95.019, 5.514, (1.59551, 39.24)),
    (-28.041, 0.271, None),
    (-27.918, 1.0, (1.84666, 23.78)),
    (-78.889, 4.503, None),  # 25
    (64.045, 4.0, (1.497, 81.54)),
    (-94.092, 6.0, None),
    (200.994, 2.3, (1.84666, 23.78)),
    (-82.706, 0.1, None),
    (-82.956, 0.9, (1.7725, 49.6)),  # 30
    (34.659, 32.582, None),
    (61.636, 4.276, (1.58267, 46.42)),
    (-76.839, 0.1, None),
    (-157.236, 0.8, (1.84666, 23.78)),
    (187.822, 48.997253, None),  # 35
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
