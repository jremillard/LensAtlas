"""US11573399B2/table-13: miniature camera lens, 3 elements, 1.74 mm, f/2.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.74 / 2.42
HALF_FIELD = 44.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.355, None),  # 1: stop
    (1.631, 0.34, (1.5444, 55.82)),
    (-9.783, 0.361, None),
    (-1.247, 0.302, (1.5444, 55.82)),
    (-3.939, 0.24, None),  # 5
    (0.442, 0.37, (1.5444, 55.82)),
    (0.541, 0.848, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.25235, 7.5841e-02, -4.6561e+00, 3.71e+01, -1.9488e+02, 6.1333e+02, -1.1336e+03, 9.5219e+02, 0.0, 0.0),
    3: (300.39, -5.3448e-01, 1.892e+00, 2.9824e+01, -8.0255e+02, 6.7747e+03, -2.6082e+04, 3.9635e+04, 0.0, 0.0),
    4: (1.2833, -3.8021e+00, 6.1493e+01, -9.4166e+02, 1.0308e+04, -7.7555e+04, 3.8253e+05, -1.1386e+06, 1.8009e+06, -1.114e+06),
    5: (-1000.0, -8.3152e+00, 9.2106e+01, -8.9354e+02, 6.1741e+03, -2.844e+04, 8.3575e+04, -1.473e+05, 1.3935e+05, -5.3016e+04),
    6: (-3.9549, -1.4023e-01, -3.1846e+00, 1.2638e+01, -2.6085e+01, 3.343e+01, -2.7347e+01, 1.3887e+01, -3.9875e+00, 4.9464e-01),
    7: (-2.2862, -7.9904e-01, 5.0586e-01, 1.2649e+00, -3.7646e+00, 4.7674e+00, -3.5117e+00, 1.5481e+00, -3.7938e-01, 3.9824e-02),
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
