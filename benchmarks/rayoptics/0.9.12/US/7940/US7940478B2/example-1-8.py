"""US7940478B2/example-1-8: camera lens, 5 elements, 14.26 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 14.26 / 2.92
HALF_FIELD = 31.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.0077, 1.3, (1.6779, 54.89)),  # 1
    (5.3933, 0.6, None),
    (7.5715, 1.95, (1.883, 40.76)),
    (28.3663, 0.25, None),
    (0.0, 1.75, None),  # 5
    (0.0, 2.0376, None),  # 6: stop
    (0.0, 1.25, None),
    (-5.2273, 0.98, (1.8081, 22.76)),
    (-15.1471, 2.88, (1.755, 52.32)),
    (-6.7013, 0.2, None),  # 10
    (23.0044, 2.94, (1.59201, 67.02)),
    (-20.7345, 8.96, None),
    (0.0, 0.5, (1.51633, 64.14)),
    (0.0, 4.6, None),
    (0.0, 1.87, (1.51633, 64.14)),  # 15
    (0.0, 0.3, None),
    (0.0, 0.7, (1.51633, 64.14)),
    (0.0, -0.709556, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.7327, -9.1467e-04, -4.4123e-05, 8.7126e-07, -2.7436e-07),
    12: (-20.0, -1.4487e-04, 4.4684e-06, -5.575e-08, 3.1253e-10),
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
