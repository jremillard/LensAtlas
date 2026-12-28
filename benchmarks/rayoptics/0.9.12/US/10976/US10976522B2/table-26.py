"""US10976522B2/table-26: wide-angle lens, 6 elements, 11.7 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 11.7 / 2.8
HALF_FIELD = 47.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.02, 7.972, (1.55332, 71.7)),  # 1
    (6.905, 1.357, None),
    (44.634, 2.206, (1.82115, 24.1)),
    (11.929, 5.38, None),
    (0.0, 0.187, None),  # 5: stop
    (5.89, 1.169, (1.55332, 71.7)),
    (8.86, 0.1, None),
    (6.835, 1.806, (1.55032, 75.5)),
    (-6.811, 0.7, (2.001, 29.1)),
    (-126.059, 0.1, None),  # 10
    (5.549, 3.072, (1.55332, 71.7)),
    (-7.842, 2.055, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A18
    1: (-1.0, -8.41842e-04, 5.97786e-05, 0.0, 3.44054e-06, 0.0, -1.20121e-06, 0.0, 5.22291e-08, 0.0, -9.74409e-10, 0.0, 7.80981e-12, 0.0, -1.50121e-14, 0.0, -6.81051e-17),
    2: (-1.0, -5.90871e-03, 3.02829e-03, 0.0, -3.92494e-04, 0.0, 1.68137e-05, 0.0, 1.41112e-06, 0.0, -1.21048e-07, 0.0, 2.37607e-09, 0.0, 0.0, 0.0, 0.0),
    3: (-1.0, 0.0, 8.06947e-03, 0.0, -1.03001e-03, 0.0, 7.98873e-05, 0.0, -3.21216e-06, 0.0, 5.0907e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 0.0, 1.00735e-02, 0.0, -2.14946e-03, 0.0, 2.10438e-04, 0.0, -1.05751e-05, 0.0, 2.15786e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -4.32775e-03, 0.0, 8.95263e-03, 0.0, -1.30761e-02, 0.0, 9.06162e-03, 0.0, -2.53424e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 0.0, 1.51607e-04, 0.0, -6.0279e-04, 0.0, 1.38593e-03, 0.0, -6.23318e-04, 0.0, 6.59382e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, -2.27262e-03, 0.0, -1.56308e-04, 0.0, 8.3614e-05, 0.0, -6.18875e-06, 0.0, 1.32104e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 0.0, -2.26415e-02, 0.0, 5.66259e-03, 0.0, -8.7546e-04, 0.0, 7.77524e-05, 0.0, -2.62727e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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
            coefs=[0.0, 0.0, *terms],  # starts with r^1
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
