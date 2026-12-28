"""US12399353B2/example-4: telephoto lens, 19 elements, 588 mm, f/4.0999. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 588 / 4.0999
HALF_FIELD = 2.07659

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (320.0114, 9.4987, (1.48749, 70.32)),  # 1
    (1556.2771, 70.0, None),
    (200.0, 14.7065, (1.433837, 95.16)),
    (-1850.8679, 66.5961, None),
    (112.1065, 14.0539, (1.433837, 95.16)),  # 5
    (-411.9826, 3.0994, None),
    (-271.7122, 2.6, (1.749504, 35.33)),
    (273.207, 41.9524, None),
    (-276.2752, 2.9954, (1.66382, 27.35)),
    (-151.1038, 0.1, None),  # 10
    (165.8791, 1.9, (1.8044, 39.61)),
    (56.1791, 10.0, (1.437001, 95.1)),
    (246.7321, 15.5701, None),
    (72.7085, 5.0, (1.627496, 59.24)),
    (437.2023, 4.2356, None),  # 15
    (608.4245, 1.4, (1.8044, 39.61)),
    (59.242, 15.3905, None),
    (1662.7369, 3.0, (1.80809, 22.74)),
    (-268.2959, 7.9411, None),
    (0.0, 6.5, None),  # 20: stop
    (173.1949, 4.4983, (1.846663, 23.78)),
    (-93.9126, 1.2, (1.755, 52.33)),
    (68.9486, 3.7146, None),
    (-79.9737, 1.2, (1.72916, 54.61)),
    (319.8993, 8.0984, None),  # 25
    (65.6157, 3.8964, (1.64769, 33.72)),
    (-6303.3612, 57.0554, None),
    (1057.7056, 6.4549, (1.77047, 29.74)),
    (-30.539, 1.26, (1.92286, 20.88)),
    (-363.686, 0.1, None),  # 30
    (143.0814, 7.4994, (1.59551, 39.21)),
    (-33.2229, 1.2, (1.49782, 82.57)),
    (-1263.0104, 19.818, None),
    (-48.8063, 1.2, (1.8485, 43.79)),
    (-70.0018, 8.7649, None),  # 35
    (0.0, 2.0, (1.5168, 64.13)),
    (0.0, 32.954713, None),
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
