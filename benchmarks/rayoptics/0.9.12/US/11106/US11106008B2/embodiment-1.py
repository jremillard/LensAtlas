"""US11106008B2/embodiment-1: miniature camera lens, 7 elements, 4.085 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 4.085 / 1.6
HALF_FIELD = 39.405

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.301, None),  # 1: stop
    (2.157, 0.427, (1.5473, 55.81)),
    (5.539, 0.101, None),
    (10.037, 0.47, (1.5473, 55.81)),
    (-30.081, 0.037, None),  # 5
    (2.722, 0.223, (1.6464, 23.54)),
    (1.898, 0.447, None),
    (7.644, 0.382, (1.5473, 55.81)),
    (-4.777, 0.234, None),
    (-1.203, 0.391, (1.6464, 23.54)),  # 10
    (-1.619, 0.076, None),
    (1.637, 0.593, (1.5473, 55.81)),
    (1.937, 0.898, None),
    (-1.331, 0.419, (1.7114, 30.23)),
    (-1.628, 0.249, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.143, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.72913, -2.2884e-02, 2.6694e-02, -8.0081e-02, 1.0172e-01, -6.9408e-02, 2.2144e-02, 3.134e-04, -1.0059e-03, -1.6805e-04),
    3: (-64.716, -2.4248e-02, 1.3695e-03, 1.6239e-02, 3.9448e-03, -3.2556e-04, -5.1917e-04, -2.583e-04, -5.7879e-05, -1.8654e-04),
    4: (54.768, -1.2239e-02, 2.0427e-02, 2.2675e-02, -2.746e-02, 2.3524e-02, -6.9357e-03, -6.1705e-03, 3.391e-03, -5.547e-04),
    5: (122.76, -2.9944e-02, 1.0595e-01, -1.7849e-01, 1.231e-01, -4.482e-02, 9.8413e-03, -2.0261e-03, -3.1138e-04, 2.9352e-04),
    6: (-6.3652, -1.9123e-01, 2.1014e-01, -3.0303e-01, 2.8511e-01, -1.4826e-01, 2.2639e-02, 2.0878e-02, -1.2571e-02, 1.8344e-03),
    7: (1.557, -2.6394e-01, 2.3577e-01, -3.8367e-01, 4.538e-01, -3.6676e-01, 1.5221e-01, -1.8293e-02, 5.6797e-03, -9.2982e-03),
    8: (-147.65, -3.1759e-02, -2.6821e-02, 7.2839e-03, 3.4437e-02, -2.7677e-02, -2.2088e-03, 4.8661e-03, 4.2597e-03, -2.2369e-03),
    9: (-57.121, -3.0951e-02, 5.0059e-02, -9.2338e-02, 2.9609e-02, 2.3531e-02, -1.2448e-02, -5.6424e-05, -4.3853e-03, 3.4712e-03),
    10: (-7.3818, 1.119e-01, -1.2791e-03, -1.0348e-01, 1.2535e-01, -6.7761e-02, 9.6758e-03, 5.7628e-04, 7.9907e-04, -6.1809e-05),
    11: (-3.2877, 1.2427e-01, -9.0109e-02, 7.6709e-02, -3.826e-02, 1.0419e-02, -2.139e-03, 1.0299e-04, 4.0116e-05, 1.8647e-05),
    12: (-14.876, -9.9022e-04, -8.3396e-02, 6.3112e-02, -2.8741e-02, 6.7709e-03, -5.0284e-04, -1.0669e-04, -3.4942e-05, 1.9618e-05),
    13: (-21.018, -1.8349e-02, -2.8139e-02, 9.9696e-03, -9.7517e-04, -1.2115e-04, -1.9238e-05, 1.02e-06, 8.9039e-07, 1.967e-07),
    14: (-5.1503, -1.8177e-01, 8.2246e-02, -1.5065e-02, 1.3463e-03, -4.8113e-05, -5.715e-06, 1.2416e-07, 1.5727e-08, 1.4219e-08),
    15: (-10.565, -1.4874e-01, 8.2972e-02, -2.7406e-02, 6.0534e-03, -8.3622e-04, 6.5151e-05, -2.7697e-06, 8.1822e-08, -2.6781e-09),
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
