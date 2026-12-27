"""US11774725B2/embodiment-1: miniature camera lens, 6 elements, 7.891 mm, f/2. RayOptics 0.9.12.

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
EPD = 7.891 / 2
HALF_FIELD = 23.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.045, None),  # 1: stop
    (2.191, 1.386, (1.5267, 76.6)),
    (-21.348, 0.172, None),
    (-37.577, 0.35, (1.5661, 37.71)),
    (12.307, 0.406, None),  # 5
    (-4.783, 0.35, (1.6153, 25.94)),
    (8.645, 0.283, None),
    (5.095, 0.35, (1.67, 19.39)),
    (13.472, 1.641, None),
    (57.479, 0.35, (1.5444, 55.82)),  # 10
    (4.998, 0.18, None),
    (63.176, 0.894, (1.6701, 19.39)),
    (-947.646, 0.25, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.668, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -2.2478e-03, 4.5667e-04, -2.3357e-03, 2.7593e-03, -2.0319e-03, 8.8211e-04, -2.2807e-04, 3.1882e-05, -1.88e-06),
    3: (-99.0, 1.4819e-02, -5.4749e-04, -2.6983e-03, 1.2525e-03, -2.8049e-04, 3.633e-05, -2.7444e-06, 1.114e-07, -1.868e-09),
    4: (-98.331, 3.1261e-02, 8.351e-03, -8.076e-03, 5.4063e-04, 3.7315e-03, -2.8393e-03, 1.0346e-03, -1.8841e-04, 1.3593e-05),
    5: (51.344, 7.4699e-03, 2.4706e-02, -3.5801e-04, -3.1199e-02, 4.241e-02, -2.6463e-02, 7.501e-03, -2.5129e-04, -2.1846e-04),
    6: (8.2992, -2.1082e-02, 1.4527e-01, -1.9118e-01, 1.7331e-01, -1.1172e-01, 4.9393e-02, -1.3703e-02, 2.0692e-03, -1.2645e-04),
    7: (-99.0, -7.7233e-02, 2.0305e-01, -2.7631e-01, 2.835e-01, -2.3012e-01, 1.3446e-01, -5.1237e-02, 1.0951e-02, -9.6988e-04),
    8: (-3.1403, -1.3368e-01, 4.7162e-02, 1.4002e-02, -1.1188e-01, 1.5993e-01, -1.3344e-01, 6.8011e-02, -2.0055e-02, 2.6351e-03),
    9: (33.586, -6.2422e-02, -7.9866e-03, 5.6015e-02, -9.7962e-02, 9.8192e-02, -6.0664e-02, 2.2719e-02, -4.5893e-03, 3.7636e-04),
    10: (99.0, -6.4884e-02, 6.0327e-03, -5.4991e-04, 1.4016e-03, -8.0118e-04, 2.0028e-04, -2.4909e-05, 1.5181e-06, -3.6343e-08),
    11: (2.5898, -7.4788e-02, 1.4686e-02, -1.8932e-03, -6.295e-04, 2.9295e-04, -4.8995e-05, 4.0381e-06, -1.6196e-07, 2.5091e-09),
    12: (97.378, -3.3898e-02, 1.7277e-02, -6.1887e-03, 1.0895e-03, -1.023e-04, 5.4303e-06, -1.6387e-07, 2.6273e-09, -1.7422e-11),
    13: (99.0, -3.3144e-02, 1.0791e-02, -2.9512e-03, 5.9252e-04, -1.0618e-04, 1.5294e-05, -1.4816e-06, 8.2356e-08, -1.9467e-09),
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
