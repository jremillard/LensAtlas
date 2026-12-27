"""US10768396B2/example-17: wide-angle lens, 16 elements, 6.106 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 6.106 / 2.88
HALF_FIELD = 61.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (39.821, 1.75, (1.816, 46.62)),  # 1
    (23.0, 10.201, None),
    (24.848, 2.0, (1.497, 81.54)),
    (8.532, 9.584, None),
    (113.233, 1.4, (1.497, 81.54)),  # 5
    (26.615, 6.852, None),
    (-54.245, 1.15, (1.91082, 35.25)),
    (49.559, 2.58, None),
    (46.316, 3.072, (2.00069, 25.46)),
    (-164.939, 22.329, None),  # 10
    (23.814, 0.5, (1.92286, 18.9)),
    (11.718, 3.136, (1.78472, 25.68)),
    (-534.088, 1.9, None),
    (0.0, 1.75, None),  # 14: stop
    (29.472, 1.851, (1.43875, 94.93)),  # 15
    (-50.433, 3.858, None),
    (116.067, 2.5, (1.497, 81.54)),
    (-13.561, 0.344, None),
    (-12.586, 0.5, (1.83481, 42.71)),
    (31.332, 3.206, None),  # 20
    (42.65, 1.098, (1.84666, 23.78)),
    (34.31, 0.1, None),
    (13.565, 0.65, (1.74, 28.3)),
    (9.557, 3.598, (1.43875, 94.93)),
    (-182.982, 0.1, None),  # 25
    (24.499, 2.893, (1.80518, 25.42)),
    (-20.831, 0.623, None),
    (-26.28, 0.5, (1.85026, 32.27)),
    (10.5, 3.934, (1.55332, 71.68)),
    (-25.08, 14.614, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 8.1667e-06, -2.0226e-07, 6.5181e-10, -6.76e-13, 0.0),
    4: (-0.7827, 3.4137e-06, 1.1615e-07, -1.0435e-08, 4.6445e-11, -6.5411e-14),
    6: (-27.7162, 2.2285e-04, -2.5634e-06, 4.3176e-08, -3.2839e-10, 1.2321e-12),
    30: (6.345, 1.4825e-04, 2.8156e-07, 1.237e-08, -3.2638e-11, 0.0),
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
