"""US10067322B2/example-4: camera lens, 13 elements, 34.3 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 34.3 / 1.45
HALF_FIELD = 32.24

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (480.322, 2.82, (1.6727, 32.1)),  # 1
    (36.983, 6.74, None),
    (119.552, 2.46, (1.51742, 52.4)),
    (42.361, 5.06, None),
    (90.295, 4.27, (1.90366, 31.3)),  # 5
    (-18601.026, 0.15, None),
    (93.603, 3.43, (1.58313, 59.4)),
    (39.044, 4.01, None),
    (62.996, 5.5, (1.91082, 35.3)),
    (-756.556, 5.93, None),  # 10
    (37.467, 5.79, (1.83481, 42.7)),
    (779.999, 3.27, None),
    (72.301, 2.99, (1.59522, 67.7)),
    (-1236.876, 1.5, (1.72825, 28.5)),
    (28.912, 8.6, None),  # 15
    (0.0, 7.36, None),  # 16: stop
    (-18.879, 1.64, (1.84666, 23.8)),
    (197.444, 1.21, (1.69934, 26.4)),
    (-209.968, 3.9, (1.91082, 35.3)),
    (-42.029, 0.27, None),  # 20
    (92.376, 7.48, (1.59522, 67.7)),
    (-33.657, 0.15, None),
    (-106.635, 3.88, (1.854, 40.4)),
    (-41.586, 39.05, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -3.29635e-06, -1.06088e-09, -8.0989e-12, 1.33588e-14, -9.4924e-18),
    23: (0.0, -6.98994e-06, -7.36799e-10, -7.33127e-12, 6.43354e-15, 0.0),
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
