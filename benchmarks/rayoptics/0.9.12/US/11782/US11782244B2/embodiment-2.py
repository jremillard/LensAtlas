"""US11782244B2/embodiment-2: wide-angle lens, 5 elements, 1.905 mm, f/2.24. RayOptics 0.9.12.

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
EPD = 1.905 / 2.24
HALF_FIELD = 59.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (-9.368, 0.416, (1.5444, 55.82)),
    (2.348, 0.437, None),
    (2.069, 0.794, (1.5444, 55.82)),
    (-3.475, 0.116, None),  # 5
    (2.179, 0.223, (1.67, 19.39)),
    (1.72, 0.091, None),
    (10.752, 0.986, (1.5346, 55.69)),
    (-0.687, 0.11, None),
    (16.091, 0.52, (1.67, 19.39)),  # 10
    (0.896, 0.439, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.447, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-27.925, 4.0226e-01, -4.4216e-01, 4.916e-01, -4.0008e-01, 2.1159e-01, -5.8972e-02, -5.8478e-03, 8.8847e-03, -1.755e-03),
    3: (5.8826, 9.1132e-01, -2.8174e+00, 1.318e+01, 1.2123e+01, -4.5917e+02, 2.3436e+03, -5.709e+03, 6.986e+03, -3.4644e+03),
    4: (1.7478, -2.993e-01, 1.6113e+01, -3.7306e+02, 4.9082e+03, -3.9458e+04, 1.9732e+05, -5.9977e+05, 1.0155e+06, -7.3552e+05),
    5: (11.856, -6.8109e-01, 2.6665e+00, -1.6088e+01, 6.6643e+01, -1.7382e+02, 2.4949e+02, -1.3306e+02, -7.9127e+01, 8.9099e+01),
    6: (-59.233, -2.5422e-01, -5.9291e+00, 7.7623e+01, -5.6973e+02, 2.5014e+03, -6.7614e+03, 1.1025e+04, -9.9425e+03, 3.7989e+03),
    7: (-44.351, -5.2375e-01, 5.0166e+00, -3.3313e+01, 1.2472e+02, -2.8629e+02, 4.0846e+02, -3.4974e+02, 1.6281e+02, -3.1247e+01),
    8: (-98.425, -7.0183e-01, 6.1274e+00, -3.0592e+01, 9.4096e+01, -1.8535e+02, 2.3234e+02, -1.7795e+02, 7.5548e+01, -1.3574e+01),
    9: (-1.274, 8.1094e-01, -2.7065e+00, 7.3521e+00, -1.5387e+01, 2.2538e+01, -2.1688e+01, 1.2862e+01, -4.2236e+00, 5.86e-01),
    10: (99.018, 1.8507e-01, -1.3063e+00, 3.2253e+00, -6.0804e+00, 7.9035e+00, -6.6075e+00, 3.3186e+00, -8.9987e-01, 1.0073e-01),
    11: (-6.5467, -5.0068e-02, -1.1581e-01, 1.7541e-01, -1.3257e-01, 6.2634e-02, -1.9365e-02, 3.812e-03, -4.3332e-04, 2.1659e-05),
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
