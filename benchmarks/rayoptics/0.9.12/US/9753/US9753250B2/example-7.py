"""US9753250B2/example-7: camera lens, 11 elements, 28.17 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 28.17 / 2.04
HALF_FIELD = 38.83

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-135.966, 1.5, (1.691, 54.82)),  # 1
    (19.834, 4.87, None),
    (93.269, 4.94, (1.90043, 37.37)),
    (-29.66, 0.01, (1.56384, 60.67)),
    (-29.66, 1.2, (1.84666, 23.78)),  # 5
    (-137.172, 10.18, None),
    (32.241, 5.99, (1.61881, 63.85)),
    (-38.246, 1.5, None),
    (0.0, 3.2, None),  # 9: stop
    (161.931, 1.1, (1.58913, 61.15)),  # 10
    (22.435, 7.13, None),
    (28.145, 6.89, (1.497, 81.54)),
    (-30.22, 0.4, None),
    (46.461, 4.4, (1.83481, 42.72)),
    (-38.227, 0.01, (1.56384, 60.67)),  # 15
    (-38.227, 1.2, (1.69895, 30.13)),
    (30.923, 5.0, None),
    (-36.664, 1.5, (1.68893, 31.16)),
    (-13749.954, 14.49, None),
    (0.0, 2.5, (1.51633, 64.14)),  # 20
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -1.33754e-05, -2.04623e-08, -8.38904e-11),
    8: (0.0, -6.22098e-06, -5.89285e-09, -8.22057e-11),
    10: (0.0, -1.13449e-05, 0.0, 0.0),
    11: (0.0, -6.17002e-06, 0.0, 0.0),
    18: (0.0, -3.02421e-05, 3.56736e-08, -9.83697e-10),
    19: (0.0, 1.69697e-05, 1.68934e-08, -1.40806e-10),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
