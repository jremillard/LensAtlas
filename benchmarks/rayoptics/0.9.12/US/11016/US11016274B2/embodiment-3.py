"""US11016274B2/embodiment-3: wide-angle lens, 13 elements, 14.4 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 14.4 / 1.83
HALF_FIELD = 56.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1180.079, 2.32, (1.58913, 61.1)),  # 1
    (23.017, 16.52, None),
    (83.14, 1.88, (1.9027, 31)),
    (22.277, 8.43, None),
    (-44.215, 1.55, (1.59522, 67.7)),  # 5
    (125.005, 4.81, (1.673, 38.1)),
    (-100.005, 0.5, None),
    (36.421, 6.55, (1.883, 40.8)),
    (-61.097, 1.89, None),
    (-488.884, 3.57, (1.883, 40.8)),  # 10
    (-46.62, 1.5, (1.53775, 74.7)),
    (19.625, 3.84, None),
    (-76.613, 1.48, (1.59522, 67.7)),
    (76.613, 0.2, None),
    (22.009, 7.35, (1.51742, 52.4)),  # 15
    (-37.419, 1.24, None),
    (0.0, 2.0, None),  # 17: stop
    (-318.985, 8.2, (1.48749, 70.2)),
    (-13.949, 1.28, (1.95375, 32.3)),
    (394.905, 0.19, None),  # 20
    (40.646, 9.16, (1.497, 81.5)),
    (-21.348, 0.2, None),
    (2812.935, 3.93, (1.53775, 74.7)),
    (-33.043, 38.79, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (0.0, 6.18326e-04, 1.77329e-05, -2.67106e-06, 4.29632e-08, 3.28702e-09, -1.41065e-10, 3.31429e-12, -1.12083e-13, 8.43003e-16, 7.31084e-17, -1.05966e-18, 4.81227e-20, -3.34316e-21, 5.31826e-23),
    2: (0.0, 8.75395e-04, -5.01644e-05, 7.23629e-06, -8.26105e-07, 4.49034e-08, -5.49574e-10, -7.56304e-11, 7.02471e-13, 4.4775e-13, -2.92132e-14, 9.35061e-16, -3.83423e-17, 1.54421e-18, -2.41715e-20),
    4: (-0.489671, 0.0, 1.65012e-05, 0.0, 5.86757e-08, 0.0, 5.90271e-11, 0.0, 2.25842e-12, 0.0, -6.5949e-15, 0.0, 0.0, 0.0, 0.0),
    8: (-3.35493, 1.4804e-04, -6.43318e-05, 1.63014e-05, -2.31953e-06, 1.22964e-07, 1.16082e-08, -2.09983e-09, 7.55857e-11, 7.20122e-12, -9.91206e-13, 6.76922e-14, -3.71235e-15, 1.42056e-16, -2.44263e-18),
    23: (-81563500.0, 0.0, -2.35386e-05, 0.0, 7.47806e-08, 0.0, -2.5273e-09, 0.0, 3.40711e-11, 0.0, -2.66461e-13, 0.0, 1.06605e-15, 0.0, -1.71741e-18),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
