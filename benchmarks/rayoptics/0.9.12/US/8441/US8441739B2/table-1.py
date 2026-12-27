"""US8441739B2/table-1: camera lens, 20 elements, 71.4 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 71.4 / 4.1
HALF_FIELD = 17.107

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (107.5999, 2.5, (1.833378, 33.17)),  # 1
    (62.4829, 8.8, (1.49782, 82.52)),
    (-3786.7547, 0.1, None),
    (62.192, 8.5, (1.49782, 82.52)),
    (2842.4167, 1.5, None),  # 5
    (2570.3752, 2.0, (1.824372, 41.37)),
    (33.8242, 5.9498, None),
    (-74.3443, 1.8, (1.488625, 71.58)),
    (36.7151, 4.7771, (1.84666, 23.78)),
    (-780.6979, 2.6316, None),  # 10
    (-49.1692, 1.8, (1.729157, 54.66)),
    (487.4476, 19.359, None),
    (133.3716, 3.4283, (1.729157, 54.66)),
    (-119.7323, 0.1, None),
    (146.3097, 2.0, (1.834, 37.16)),  # 15
    (42.6439, 5.9, (1.603001, 65.46)),
    (-89.8556, 13.065, None),
    (-50.0, 2.0, (1.761705, 29.19)),
    (-69.7595, 18.897, None),
    (0.0, 0.0, None),  # 20: stop
    (52.0128, 3.7289, (1.716445, 55.44)),
    (-358.6198, 0.1, None),
    (44.5918, 4.0, (1.49782, 82.52)),
    (-375.0581, 2.0, (1.849814, 30.97)),
    (50.795, 18.7122, None),  # 25
    (0.0, 2.0, None),
    (69.5944, 3.4, (1.80809, 22.79)),
    (-100.4799, 1.6, (1.657677, 54.98)),
    (34.2068, 2.641, None),
    (-346.143, 1.6, (1.841009, 30.09)),  # 30
    (70.2413, 3.0, None),
    (55.6811, 3.9, (1.514739, 64.49)),
    (-95.4983, 0.1, None),
    (59.3918, 3.9, (1.514062, 64.62)),
    (-131.7941, 4.9899, None),  # 35
    (-37.0818, 1.9, (1.800999, 34.96)),
    (-73.3082, 51.904223, None),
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
