"""US12782697B2/example-5: camera lens, 25 elements, 10 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 29
EPD = 10 / 2.1
HALF_FIELD = 28.81

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-359.395, 2.5, (1.757, 47.8)),  # 1
    (396.597, 3.49, None),
    (3117.014, 2.5, (1.801, 35)),
    (428.503, 10.31, (1.53775, 74.7)),
    (-298.825, 0.2, None),  # 5
    (308.225, 11.09, (1.43387, 95.1)),
    (-319.836, 9.01, None),
    (206.781, 7.07, (1.43387, 95.1)),
    (902.408, 0.2, None),
    (165.759, 8.02, (1.43387, 95.1)),  # 10
    (654.064, 0.2, None),
    (127.264, 8.35, (1.43875, 94.7)),
    (366.196, 0.48, None),
    (145.267, 1.0, (1.883, 40.8)),
    (20.067, 8.39, None),  # 15
    (-71.498, 0.9, (1.816, 46.6)),
    (143.171, 0.7, None),
    (64.307, 6.39, (1.8081, 22.8)),
    (-50.81, 4.06, None),
    (-58.234, 1.5, (1.816, 46.6)),  # 20
    (0.0, 123.36, None),
    (-45.236, 1.3, (1.72916, 54.7)),
    (72.15, 3.8, (1.84666, 23.8)),
    (21853.295, 14.95, None),
    (-222.662, 4.63, (1.60738, 56.8)),  # 25
    (-52.201, 0.15, None),
    (163.221, 4.62, (1.51823, 58.9)),
    (-121.111, 5.61, None),
    (0.0, 1.0, None),  # 29: stop
    (40.232, 8.83, (1.48749, 70.2)),  # 30
    (-88.682, 1.5, (1.801, 35)),
    (337.95, 0.15, None),
    (24.493, 7.82, (1.48749, 70.2)),
    (147.581, 1.5, (1.883, 40.8)),
    (22.564, 39.7, None),  # 35
    (507.251, 5.75, (1.57501, 41.5)),
    (-36.972, 0.2, None),
    (113.617, 1.2, (1.816, 46.6)),
    (19.51, 8.03, (1.51742, 52.4)),
    (-94.0, 0.2, None),  # 40
    (26.835, 5.65, (1.497, 81.5)),
    (-141.83, 1.2, (1.883, 40.8)),
    (32.898, 1.0, None),
    (19.848, 2.86, (1.51742, 52.4)),
    (34.69, 3.8, None),  # 45
    (0.0, 33.0, (1.60859, 46.4)),
    (0.0, 13.2, (1.5168, 64.2)),
    (0.0, 8.9, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    21: (-6773710000000000.0, -3.77917e-06, -3.26883e-09, -1.3112e-11),
}  # fmt: skip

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
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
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
