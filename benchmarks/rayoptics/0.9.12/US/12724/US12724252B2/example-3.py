"""US12724252B2/example-3: wide-angle lens, 9 elements, 18.4 mm, f/5.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 18.4 / 5.71
HALF_FIELD = 50.22

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (130.766, 1.2, (1.727926, 49.17)),  # 1
    (7.203, 2.864, None),
    (14.601, 0.9, (1.49782, 82.57)),
    (8.389, 3.0, (1.749341, 42.57)),
    (27.175, 6.596, None),  # 5
    (0.0, 0.7, None),
    (0.0, 0.5, None),  # 7: stop
    (8.814, 1.749, (1.496997, 81.61)),
    (112.334, 0.442, None),
    (10.063, 1.308, (1.531131, 55.75)),  # 10
    (10.297, 0.5, None),
    (33.074, 3.477, (1.496997, 81.61)),
    (-7.477, 0.9, (1.619518, 36.33)),
    (-32.358, 7.308, None),
    (-9.518, 1.2, (1.882023, 37.22)),  # 15
    (-15.063, 4.787, None),
    (126.42, 3.455, (1.90043, 37.37)),
    (-100.736, 8.643947, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.0, 1.0197e-06, -8.9402e-08, -2.7648e-10, 3.7893e-12),
    2: (0.0, -2.6735e-05, -6.0936e-07, 1.625e-09, -4.0421e-10),
    14: (0.0, 3.1906e-04, 4.8473e-06, 7.4277e-08, 3.264e-09),
    15: (0.0, 2.4482e-04, -2.4107e-06, 1.3351e-09, -4.9608e-12),
    16: (0.333, 2.7878e-04, -1.9504e-06, 8.178e-09, -8.9157e-12),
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
