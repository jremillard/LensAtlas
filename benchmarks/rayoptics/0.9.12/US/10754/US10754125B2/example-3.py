"""US10754125B2/example-3: wide-angle lens, 5 elements, 2.59 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 2.59 / 1.8
HALF_FIELD = 51.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.051, None),  # 1: stop
    (2.4369, 0.3986, (1.544, 55.86)),
    (9.0, 0.0927, None),
    (9.6512, 0.4716, (1.535, 55.66)),
    (-2.5036, 0.3223, None),  # 5
    (-0.8138, 0.2759, (1.661, 20.37)),
    (-1.667, 0.02, None),
    (7.4351, 0.4583, (1.544, 55.86)),
    (-1.7587, 0.02, None),
    (0.0, 0.3458, (1.614, 25.58)),  # 10
    (0.0, 0.0673, None),
    (1.0121, 0.4133, (1.535, 55.66)),
    (0.6899, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.4145, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-3.260016, -7.527715e-02, 2.319407e-02, -2.762643e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -2.220918e-01, -8.729089e-02, -6.155922e-01, 7.070838e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-37.82225, -1.512366e-01, -2.817847e-01, -1.869433e-01, -8.875539e-02, 4.416396e-01, 0.0, 0.0, 0.0, 0.0),
    5: (-1.826789, -1.504052e-01, 1.138025e-02, -3.627602e-01, -4.029084e-01, 2.133227e+00, -2.637456e+00, 1.077927e+00, 0.0, 0.0),
    6: (-1.081, 7.168343e-02, -7.631071e-01, 3.243245e+00, -6.825057e+00, 7.731701e+00, -4.665493e+00, 1.329231e+00, 0.0, 0.0),
    7: (0.0, -8.02963e-02, -3.797023e-01, 2.386234e+00, -4.836478e+00, 5.042076e+00, -2.735304e+00, 6.183892e-01, 0.0, 0.0),
    8: (32.62137, -5.161471e-01, 1.553392e+00, -2.600186e+00, 2.83558e+00, -2.213846e+00, 1.186491e+00, -3.846535e-01, 5.504336e-02, 0.0),
    9: (-6.046067, -1.232851e-01, 7.682042e-01, -1.723019e+00, 2.275904e+00, -1.864006e+00, 8.995568e-01, -2.312642e-01, 2.441071e-02, 0.0),
    10: (0.0, 8.568401e-01, -1.716235e+00, 1.863763e+00, -1.443339e+00, 8.79501e-01, -4.454881e-01, 1.634907e-01, -3.454872e-02, 3.00397e-03),
    11: (0.0, 1.246105e+00, -2.748763e+00, 3.331651e+00, -2.638124e+00, 1.384832e+00, -4.721943e-01, 9.966285e-02, -1.175873e-02, 5.906561e-04),
    12: (-1.761221, -2.136159e-01, -4.537272e-03, -1.109148e-01, 2.149159e-01, -1.39431e-01, 4.553733e-02, -8.137865e-03, 7.620464e-04, -2.935038e-05),
    13: (-4.174866, -6.128761e-02, -8.416284e-02, 9.542871e-02, -4.285154e-02, 1.048277e-02, -1.476898e-03, 1.140672e-04, -3.944055e-06, 2.110647e-08),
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
