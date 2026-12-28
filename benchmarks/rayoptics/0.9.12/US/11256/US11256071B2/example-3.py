"""US11256071B2/example-3: camera lens, 15 elements, 51.18 mm, f/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 51.18 / 1.24
HALF_FIELD = 22.92

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (78.899, 8.9, (1.804, 46.6)),  # 1
    (-67.718, 1.64, (1.68893, 31.1)),
    (47.472, 0.2, None),
    (40.92, 7.47, (2.001, 29.1)),
    (1429.704, 0.4, None),  # 5
    (72.656, 1.4, (1.6134, 44.3)),
    (24.711, 6.8, None),
    (-324.647, 5.8, (1.91082, 35.3)),
    (-31.915, 1.9, (1.738, 32.3)),
    (298.008, 3.1, None),  # 10
    (0.0, 2.9, None),  # 11: stop
    (-63.639, 9.2, (1.497, 81.5)),
    (-19.466, 1.29, (1.738, 32.3)),
    (-73.147, 0.44, None),
    (307.461, 7.29, (1.76385, 48.5)),  # 15
    (-33.624, 1.28, (1.66565, 35.6)),
    (109.612, 1.79, None),
    (244.351, 7.96, (1.883, 40.8)),
    (-42.656, 1.0, None),
    (52.456, 8.77, (1.883, 40.8)),  # 20
    (-63.325, 1.54, (1.59551, 39.2)),
    (37.881, 7.14, None),
    (-60.219, 1.21, (1.673, 38.1)),
    (84.63, 4.8, (1.804, 46.6)),
    (-271.123, 14.78, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.87321e-06, -2.04579e-09, 5.76182e-12, -1.07978e-14, 8.19265e-18),
    18: (0.0, -1.48368e-06, 1.04147e-08, -6.04874e-11, 1.7441e-13, -1.93793e-16),
    25: (0.0, 2.137e-06, 1.42005e-08, -5.68578e-11, 1.36417e-13, -1.25415e-16),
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
