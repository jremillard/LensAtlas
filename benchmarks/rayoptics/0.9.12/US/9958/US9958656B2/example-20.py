"""US9958656B2/example-20: wide-angle lens, 18 elements, 6.12 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 6.12 / 2.88
HALF_FIELD = 61.22

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (42.379, 2.5, (1.73, 51.37)),  # 1
    (26.0, 4.95, None),
    (21.383, 2.8, (1.497, 81.61)),
    (7.778, 11.67, None),
    (16.453, 1.5, (1.497, 81.61)),  # 5
    (11.672, 5.94, None),
    (-651.99, 1.15, (1.497, 81.61)),
    (17.319, 3.38, None),
    (19.538, 2.48, (1.91082, 35.25)),
    (30.349, 14.83, None),  # 10
    (46.648, 0.7, (1.90366, 31.32)),
    (15.189, 3.83, (1.65412, 39.68)),
    (-34.871, 5.88, None),
    (0.0, 1.1, None),  # 14: stop
    (-582.288, 2.07, (1.51742, 52.43)),  # 15
    (-18.513, 0.1, None),
    (-28.291, 0.7, (1.91082, 35.25)),
    (61.296, 0.1, None),
    (21.509, 2.5, (1.8081, 22.76)),
    (-68.495, 0.33, None),  # 20
    (-34.588, 0.74, (1.91082, 35.25)),
    (35.798, 5.94, None),
    (14.272, 3.85, (1.497, 81.54)),
    (-74.069, 0.1, None),
    (34.532, 0.7, (1.883, 40.76)),  # 25
    (11.398, 3.66, (1.497, 81.61)),
    (279.489, 0.19, None),
    (24.986, 5.08, (1.497, 81.61)),
    (-14.208, 0.1, None),
    (-24.581, 0.7, (1.51633, 64.14)),  # 30
    (11.928, 7.0, (1.497, 81.54)),
    (-13.997, 0.3, None),
    (-14.78, 1.33, (1.6935, 53.28)),
    (-198.144, 14.66, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.65, -2.80409e-05, -3.07351e-08, 2.93806e-10, -5.58279e-13, 4.4693e-16),
    4: (-0.917, 1.72731e-05, -2.75487e-07, -1.419e-09, 4.76038e-12, 5.37084e-15),
    5: (-1.754, -1.77069e-04, 3.04854e-07, 2.39607e-09, -1.03995e-11, 1.23846e-14),
    6: (-5.053, 1.15629e-04, -2.98533e-06, 4.33574e-08, -2.72864e-10, 7.78197e-13),
    23: (0.0, -3.36547e-05, 5.89797e-07, -1.10876e-09, 8.89272e-11, 0.0),
    24: (0.0, 6.05585e-05, 1.1031e-06, -2.14934e-09, 1.61473e-10, 0.0),
    34: (0.0, 8.67321e-05, 1.9069e-07, -1.63483e-09, 6.73794e-11, -4.6122e-13),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
