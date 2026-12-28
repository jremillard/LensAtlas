"""US12366729B2/example-4: telephoto lens, 18 elements, 489.999 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 489.999 / 4.12
HALF_FIELD = 2.4973

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (605.7714, 7.7, (1.5186, 69.89)),  # 1
    (-1237.2872, 0.1, None),
    (174.2647, 11.0, (1.433852, 95.25)),
    (1248.1242, 90.0, None),
    (139.4073, 9.5, (1.433852, 95.25)),  # 5
    (-394.6806, 0.1, None),
    (-416.7878, 3.0, (1.68376, 37.64)),
    (311.9273, 38.0387, None),
    (264.0151, 5.5, (1.66382, 27.35)),
    (-220.4922, 0.1, None),  # 10
    (-227.6958, 1.8, (1.749504, 35.33)),
    (61.1365, 7.0, (1.49782, 82.57)),
    (347.8815, 55.7987, None),
    (88.5914, 4.7, (1.618, 63.34)),
    (2512.1476, 5.2588, None),  # 15
    (55.3644, 3.4, (1.71736, 29.57)),
    (486.2738, 1.8, (1.90265, 35.77)),
    (40.1605, 4.5377, None),
    (0.0, 7.1393, None),  # 19: stop
    (-128.7433, 1.8, (1.910822, 35.25)),  # 20
    (138.3499, 1.7366, None),
    (-99.4862, 3.6, (1.846663, 23.78)),
    (-40.3762, 1.8, (1.49782, 82.57)),
    (210.1593, 4.6, None),
    (95.7887, 2.8, (1.654115, 39.68)),  # 25
    (940.3466, 47.9268, None),
    (60.3348, 6.5, (1.7725, 49.62)),
    (-164.6556, 12.4211, None),
    (0.0, 1.5, (1.5168, 63.88)),
    (0.0, 1.5214, None),  # 30
    (-554.1343, 1.5, (1.72916, 54.61)),
    (26.9921, 9.8, (1.61266, 44.46)),
    (-33.4928, 1.5, (2.000694, 25.46)),
    (-1558.9711, 49.8394, None),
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
