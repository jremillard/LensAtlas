"""US12474551B2/example-2: camera lens, 11 elements, 29.21 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 29.21 / 2.9
HALF_FIELD = 24.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.20363, 1.0, (1.51633, 64.06)),  # 1
    (8.84043, 2.195, None),
    (76.50126, 0.82, (1.62041, 60.29)),
    (17.94823, 2.376, (1.7552, 27.53)),
    (-363.8454, 2.0, None),  # 5
    (0.0, 5.947, None),  # 6: stop
    (94.45673, 4.116, (1.497, 81.54)),
    (-13.94981, 1.813, None),
    (-11.84105, 1.001, (1.71736, 29.5)),
    (30.49914, 4.542, (1.53775, 74.7)),  # 10
    (-18.07418, 0.514, None),
    (35.38398, 4.997, (1.67686, 54.8)),
    (-15.89755, 2.0, None),
    (-336.40992, 2.137, (1.98613, 16.48)),
    (-35.56214, 0.529, None),  # 15
    (-39.65745, 1.804, (1.51633, 64.14)),
    (-25.44229, 0.85, (1.90043, 37.37)),
    (16.25033, 11.103, None),
    (249.88692, 4.002, (1.58313, 59.38)),
    (-46.26702, 15.446, None),  # 20
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.084, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    1: (0.0, 1.4788034e-04, 0.0, -5.5884692e-06, 0.0, 1.432432e-07, 0.0, -2.4642472e-09, 0.0, 2.1130333e-11, 0.0, -5.5493747e-15, 0.0, -7.8781433e-16, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 1.079783e-04, 0.0, -5.2823446e-06, 0.0, 3.5459254e-08, 0.0, 2.5556827e-09, 0.0, -1.3952316e-10, 0.0, 2.8366966e-12, 0.0, -2.2421138e-14, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -2.4949955e-05, 0.0, 1.5179484e-07, 0.0, -1.5602022e-09, 0.0, -9.5020633e-11, 0.0, 2.9332264e-12, 0.0, -3.2086009e-14, 0.0, 1.1693595e-16, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 4.4783325e-05, 0.0, 1.5374227e-07, 0.0, -4.5184911e-09, 0.0, 3.9887922e-11, 0.0, 2.6545658e-13, 0.0, -6.2628824e-15, 0.0, 2.0410709e-17, 0.0, 0.0, 0.0, 0.0),
    19: (0.0, 1.3694908e-05, 2.8271635e-07, -4.4295197e-08, 2.0878762e-09, 1.0686059e-10, -7.9030083e-12, -7.5046195e-13, 3.994896e-14, -3.3936653e-15, 3.568642e-17, 3.7528079e-17, -6.3644724e-18, 4.3606782e-20, 1.3240476e-20, 2.8268675e-21, 3.2062063e-23, -9.4954975e-25),
    20: (0.0, 1.7439327e-05, -3.3960117e-07, 8.2788177e-09, 4.6960385e-09, -4.4123357e-10, -2.8559426e-12, -4.1356693e-13, 8.774373e-15, 5.9267939e-16, -1.0246854e-16, 3.9021976e-17, 1.7136237e-18, -3.5264233e-19, -1.5258323e-20, -6.5241468e-22, 2.2996167e-22, 6.0848408e-24),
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
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
