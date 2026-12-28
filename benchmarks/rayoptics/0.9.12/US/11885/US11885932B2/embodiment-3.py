"""US11885932B2/embodiment-3: miniature camera lens, 5 elements, 4.042 mm, f/2.6. RayOptics 0.9.12.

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
EPD = 4.042 / 2.6
HALF_FIELD = 33.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.172, None),  # 1: stop
    (1.495, 0.815, (1.5444, 55.82)),
    (4.534, 0.078, None),
    (48.557, 0.2, (1.67, 19.39)),
    (10.51, 0.733, None),  # 5
    (7.228, 0.616, (1.67, 19.39)),
    (4.309, 0.293, None),
    (21.538, 0.421, (1.6359, 23.82)),
    (-5.523, 0.345, None),
    (1.986, 0.369, (1.5661, 37.71)),  # 10
    (1.145, 0.283, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.392, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.7795, -6.8413e-02, -4.8469e-02, -2.7017e-01, 1.8925e+00, -9.2784e+00, 2.588e+01, -4.2985e+01, 3.9027e+01, -1.5242e+01),
    3: (41.672, -1.764e-01, 2.225e-01, -7.1309e+00, 7.6782e+01, -4.8703e+02, 1.8766e+03, -4.3348e+03, 5.5192e+03, -2.9899e+03),
    4: (-99.0, -1.1695e-01, -2.2955e-01, 4.5839e+00, -4.1949e+01, 2.4764e+02, -9.0617e+02, 1.9878e+03, -2.3917e+03, 1.2139e+03),
    5: (47.476, -1.0759e-02, -3.0788e-02, 1.9967e+00, -1.4059e+01, 6.7683e+01, -2.097e+02, 3.9708e+02, -4.1749e+02, 1.8687e+02),
    6: (-77.672, -3.4845e-02, -6.1328e-02, 1.9178e-01, -3.6914e-01, 3.8983e-01, -1.9535e-01, -9.1861e-03, 5.0473e-02, -1.4875e-02),
    7: (3.9629, -3.9559e-02, -9.5166e-02, 1.9942e-01, -2.3349e-01, 1.7838e-01, -8.9422e-02, 2.8085e-02, -4.9752e-03, 3.7718e-04),
    8: (-24.076, 7.5623e-02, -1.6639e-01, 1.1655e-01, -2.8515e-02, -1.3374e-02, 1.2617e-02, -4.0924e-03, 6.3342e-04, -3.941e-05),
    9: (-24.938, 5.6548e-02, -1.1431e-01, 6.3444e-02, 4.4617e-03, -2.4857e-02, 1.4412e-02, -4.0392e-03, 5.7588e-04, -3.3513e-05),
    10: (-15.81, -5.5427e-02, -2.5739e-01, 3.4163e-01, -2.207e-01, 8.6735e-02, -2.1421e-02, 3.2393e-03, -2.7392e-04, 9.913e-06),
    11: (-2.9015, -1.8106e-01, 6.4406e-02, 2.4666e-04, -9.8377e-03, 3.9868e-03, -7.58e-04, 7.077e-05, -2.2528e-06, -4.5169e-08),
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
