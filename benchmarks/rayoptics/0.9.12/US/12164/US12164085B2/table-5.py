"""US12164085B2/table-5: miniature camera lens, 5 elements, 3.405 mm, f/2.23. RayOptics 0.9.12.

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
EPD = 3.405 / 2.23
HALF_FIELD = 39.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.186, None),  # 1: stop
    (1.357, 0.542, (1.5444, 55.82)),
    (-35.146, 0.033, None),
    (45.164, 0.23, (1.661, 20.53)),
    (3.013, 0.399, None),  # 5
    (-5.413, 0.67, (1.5444, 55.82)),
    (-54.115, 0.224, None),
    (3.004, 0.482, (1.5444, 55.82)),
    (-1.992, 0.303, None),
    (-8.726, 0.348, (1.5346, 55.69)),  # 10
    (1.251, 0.438, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.312, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.21288, -5.1244e-02, 3.9774e-01, -3.7259e+00, 2.0368e+01, -7.1461e+01, 1.5678e+02, -2.0909e+02, 1.5497e+02, -4.9218e+01),
    3: (-1000.0, -9.9397e-02, 3.0178e-01, -1.8236e+00, 1.6188e+01, -8.4026e+01, 2.3422e+02, -3.6897e+02, 3.1434e+02, -1.1383e+02),
    4: (1000.0, -1.2239e-02, 2.9544e-01, -3.8027e-02, 4.0925e+00, -3.7936e+01, 1.2586e+02, -2.1236e+02, 1.8983e+02, -7.3439e+01),
    5: (-27.195, 1.7559e-01, 6.8397e-01, -6.6434e+00, 4.8634e+01, -2.2154e+02, 6.1491e+02, -1.0101e+03, 9.072e+02, -3.45e+02),
    6: (15.196, -1.8507e-01, 3.2615e-01, -3.1641e+00, 2.1715e+01, -8.7222e+01, 2.0644e+02, -2.8943e+02, 2.25e+02, -7.4785e+01),
    7: (704.99, -2.9956e-01, 6.898e-02, -1.7912e-01, 1.1991e+00, -3.5707e+00, 5.6986e+00, -5.1494e+00, 2.4887e+00, -4.9646e-01),
    8: (-18.033, 1.0911e-01, -5.7448e-01, 1.3406e+00, -2.1284e+00, 2.1792e+00, -1.4581e+00, 6.0782e-01, -1.4007e-01, 1.342e-02),
    9: (0.038065, 4.3918e-01, -8.4691e-01, 1.3329e+00, -1.3387e+00, 8.3878e-01, -3.2979e-01, 7.9534e-02, -1.0773e-02, 6.2777e-04),
    10: (15.011, -1.8676e-01, -2.8259e-01, 6.7112e-01, -5.4247e-01, 2.4212e-01, -6.5636e-02, 1.0813e-02, -1.0012e-03, 4.0149e-05),
    11: (-6.9022, -1.7589e-01, 6.91e-02, 1.7884e-02, -3.463e-02, 1.7974e-02, -5.0739e-03, 8.3666e-04, -7.561e-05, 2.8902e-06),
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
