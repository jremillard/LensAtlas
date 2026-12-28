"""US12687709B2/example-4: camera lens, 16 elements, 91.8 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 91.8 / 2.85
HALF_FIELD = 13.43

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (408.2969, 3.38, (1.83481, 42.73)),  # 1
    (-272.198, 0.2, None),
    (88.8401, 1.2, (1.85451, 25.15)),
    (40.6806, 7.283, (1.59319, 67.9)),
    (-2294.7045, 0.2, None),  # 5
    (44.6204, 4.666, (1.59319, 67.9)),
    (181.6868, 2.004, None),
    (-474.3707, 1.1, (1.5186, 69.89)),
    (37.2782, 2.943, None),
    (257.8909, 1.1, (1.72047, 34.71)),  # 10
    (35.7865, 2.739, (1.94594, 17.98)),
    (67.2338, 22.744, None),
    (0.0, 23.943, None),  # 13: stop
    (80.296, 2.599, (1.85225, 41.93)),
    (-261.2143, 0.2, None),  # 15
    (103.5562, 1.127, (1.85451, 25.15)),
    (33.2058, 5.48, (1.59319, 67.9)),
    (-115.1949, 2.371, None),
    (-489.7555, 1.182, (1.90412, 28.78)),
    (84.0357, 2.0, None),  # 20
    (1584.8325, 1.1, (1.5186, 69.89)),
    (30.4557, 3.319, (1.94594, 17.98)),
    (42.4678, 3.0, None),
    (50.1735, 1.1, (2.00069, 25.46)),
    (29.4301, 7.673, (1.81892, 43.48)),  # 25
    (-234.4595, 24.209, None),
    (-20.3038, 1.5, (1.5168, 64.13)),
    (-38.3517, 13.941924, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -1.39939e-07, -9.81797e-11, -3.74424e-13, 1.22198e-15, -1.9326e-18),
    27: (0.0, 1.58902e-05, 1.67973e-08, 2.63185e-11, -9.61351e-14, 5.6942e-16),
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
