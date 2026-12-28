"""US11016274B2/embodiment-6: wide-angle lens, 13 elements, 17.83 mm, f/1.7. RayOptics 0.9.12.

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
EPD = 17.83 / 1.7
HALF_FIELD = 50.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1136.931, 2.32, (1.58313, 59.4)),  # 1
    (22.749, 15.34, None),
    (74.032, 1.88, (1.9027, 31)),
    (32.21, 9.39, None),
    (-41.165, 1.55, (1.497, 81.5)),  # 5
    (91.886, 5.92, (1.90043, 37.4)),
    (-90.508, 0.5, None),
    (63.384, 5.75, (1.9027, 31)),
    (-128.499, 2.52, None),
    (125.91, 4.66, (1.816, 46.6)),  # 10
    (-46.62, 1.5, (1.51742, 52.4)),
    (19.625, 4.84, None),
    (-76.613, 1.68, (1.56732, 42.8)),
    (76.613, 0.2, None),
    (23.374, 7.18, (1.497, 81.5)),  # 15
    (-72.695, 1.24, None),
    (0.0, 2.0, None),  # 17: stop
    (-94.929, 7.57, (1.497, 81.5)),
    (-15.574, 1.28, (1.8919, 37.1)),
    (-150.999, 0.19, None),  # 20
    (45.933, 9.38, (1.497, 81.5)),
    (-24.756, 0.2, None),
    (4276.573, 5.58, (1.51633, 64.1)),
    (-41.214, 41.36, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (0.0, 7.10659e-04, -1.43631e-05, -6.59966e-07, 2.8368e-09, 4.40268e-09, -2.55113e-10, 6.34594e-12, -8.65537e-14, 1.33335e-15, -3.98936e-17, 1.27279e-20, 1.00617e-19, -4.24417e-21, 5.53976e-23),
    2: (0.0, 9.30501e-04, -8.46935e-05, 1.12556e-05, -1.35642e-06, 9.15283e-08, -2.45578e-09, -7.26938e-11, 3.31914e-12, 3.81277e-13, -3.05445e-14, 9.69473e-16, -3.60729e-17, 1.50361e-18, -2.4881e-20),
    4: (-0.89398, 0.0, 2.09271e-05, 0.0, 7.65116e-08, 0.0, -3.83676e-10, 0.0, 3.40334e-12, 0.0, -6.854e-15, 0.0, 0.0, 0.0, 0.0),
    8: (-4.19503, 1.01824e-04, -4.17127e-05, 1.18492e-05, -1.64828e-06, 7.56276e-08, 1.05162e-08, -1.73354e-09, 6.88682e-11, 5.95968e-12, -1.00599e-12, 7.45637e-14, -3.53901e-15, 1.02461e-16, -1.34229e-18),
    23: (-218049000.0, 0.0, -1.93727e-05, 0.0, 6.69563e-09, 0.0, -7.31034e-10, 0.0, 1.01393e-11, 0.0, -8.18714e-14, 0.0, 3.32855e-16, 0.0, -5.39375e-19),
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
