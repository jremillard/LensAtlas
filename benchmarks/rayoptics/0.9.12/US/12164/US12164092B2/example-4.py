"""US12164092B2/example-4: telephoto lens, 22 elements, 105 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 105 / 4.6
HALF_FIELD = 11.63

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (107.6827, 7.892, (1.6172, 53.97)),  # 1
    (394.9933, 0.1, None),
    (159.0936, 2.7, (1.65412, 39.68)),
    (63.4813, 0.4, None),
    (63.2835, 13.01, (1.43385, 95.23)),  # 5
    (2117.9666, 1.133, None),
    (-497.9468, 3.142, (1.75211, 25.05)),
    (-77.215, 1.2, (1.801, 34.92)),
    (-1507.8397, 2.012, None),
    (-227.5884, 1.2, (1.741, 52.76)),  # 10
    (44.1738, 3.305, (1.95, 29.37)),
    (88.158, 3.0, None),
    (856.2252, 1.2, (1.755, 52.33)),
    (154.4691, 39.278, None),
    (90.7956, 4.667, (1.49782, 82.57)),  # 15
    (-91.3253, 0.1, None),
    (82.4837, 4.664, (1.5168, 64.13)),
    (-91.7339, 1.273, (1.90265, 35.77)),
    (3838.7049, 5.889, None),
    (0.0, 4.004, None),  # 20: stop
    (-38.3095, 1.201, (1.5927, 35.31)),
    (34.8427, 3.809, (1.78472, 25.64)),
    (248.9195, 5.408, None),
    (-79.5459, 2.986, (1.95, 29.37)),
    (-37.2045, 0.1, None),  # 25
    (132.6307, 5.482, (1.48749, 70.32)),
    (-29.3373, 1.2, (1.84666, 23.88)),
    (-127.7351, 0.1, None),
    (76.9312, 2.621, (1.801, 34.92)),
    (-4278.2232, 18.534, None),  # 30
    (53.5368, 1.2, (1.90265, 35.77)),
    (27.4706, 3.171, None),
    (-253.7258, 2.603, (1.71736, 29.52)),
    (-46.3667, 6.127, None),
    (-48.6736, 1.2, (1.72916, 54.09)),  # 35
    (65.5991, 0.1, None),
    (41.6441, 3.079, (1.71736, 29.52)),
    (294.9036, 5.455, None),
    (236.229, 1.2, (2.00272, 19.32)),
    (166.7882, 54.014, None),  # 40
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
