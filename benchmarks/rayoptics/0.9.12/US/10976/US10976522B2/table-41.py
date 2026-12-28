"""US10976522B2/table-41: wide-angle lens, 5 elements, 8 mm, f/2.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 8 / 2.81
HALF_FIELD = 47.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.45, 2.961, (1.58313, 59.5)),  # 1
    (5.666, 2.762, None),
    (316.697, 4.034, (1.68893, 31.2)),
    (9.448, 4.356, None),
    (0.0, 1.025, None),  # 5: stop
    (0.0, 0.405, None),
    (6.156, 2.009, (1.55332, 71.7)),
    (-5.677, 1.511, None),
    (11.6, 0.7, (1.94595, 18)),
    (5.554, 0.266, None),  # 10
    (9.201, 2.47, (1.55332, 71.7)),
    (-11.24, 2.0, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.1, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A18
    1: (-1.0, -2.89298e-03, 9.50491e-04, 0.0, -1.24181e-05, 0.0, -1.73384e-06, 0.0, 8.47286e-08, 0.0, -2.01585e-09, 0.0, 2.05276e-11, 0.0, 2.50203e-14, 0.0, -1.28769e-15),
    2: (-1.0, -5.54668e-03, 2.87774e-03, 0.0, 2.67249e-05, 0.0, -1.4617e-05, 0.0, 1.43244e-06, 0.0, -5.65306e-08, 0.0, 7.85141e-10, 0.0, 0.0, 0.0, 0.0),
    3: (-1.0, 0.0, 2.63174e-03, 0.0, -1.13023e-04, 0.0, 3.3921e-06, 0.0, -7.44324e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 0.0, 8.27717e-04, 0.0, -2.76696e-04, 0.0, 1.45274e-05, 0.0, -3.38235e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 0.0, -2.90329e-03, 0.0, -1.79388e-04, 0.0, -9.01462e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 0.0, 1.81098e-03, 0.0, -2.28901e-04, 0.0, -2.47345e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, 1.13985e-04, 0.0, 9.68772e-04, 0.0, -2.27813e-04, 0.0, 2.44565e-05, 0.0, -1.04221e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 0.0, -1.89986e-02, 0.0, 4.26755e-03, 0.0, -5.50878e-04, 0.0, 3.97413e-05, 0.0, -1.20401e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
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
