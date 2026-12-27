"""US10678021B2/example-4: miniature camera lens, 6 elements, 5.57 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 5.57 / 1.85
HALF_FIELD = 39.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.6864, None),  # 1: stop
    (1.8569, 0.91, (1.544, 55.86)),
    (5.0049, 0.0603, None),
    (5.1448, 0.272, (1.661, 20.37)),
    (3.4735, 0.4625, None),  # 5
    (8.3024, 0.31, (1.661, 20.37)),
    (6.7689, 0.2203, None),
    (-10.0238, 0.6302, (1.535, 55.66)),
    (-4.443, 0.8128, None),
    (4.8191, 0.55, (1.661, 20.37)),  # 10
    (4.3335, 0.1947, None),
    (3.6522, 0.501, (1.535, 55.66)),
    (1.9622, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.6567, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -9.111594e-03, 4.390541e-02, -1.18054e-01, 2.000953e-01, -2.130619e-01, 1.422831e-01, -5.789803e-02, 1.314307e-02, -1.286694e-03),
    3: (0.0, -1.375849e-01, 1.861026e-01, -2.227964e-01, 2.776258e-01, -2.788869e-01, 1.86863e-01, -7.704877e-02, 1.767026e-02, -1.73168e-03),
    4: (0.0, -1.594074e-01, 2.243824e-01, -1.887395e-01, 1.57848e-01, -1.409545e-01, 1.028481e-01, -4.896303e-02, 1.325383e-02, -1.546597e-03),
    5: (0.0, -7.325244e-02, 3.004185e-01, -8.856036e-01, 2.136778e+00, -3.415915e+00, 3.486739e+00, -2.181214e+00, 7.619823e-01, -1.132203e-01),
    6: (0.0, -9.922091e-02, 1.650987e-01, -6.422379e-01, 1.595913e+00, -2.533675e+00, 2.543245e+00, -1.570309e+00, 5.459317e-01, -8.174229e-02),
    7: (0.0, -9.510008e-02, 6.241214e-02, -1.284175e-01, 2.124838e-01, -2.472751e-01, 1.877763e-01, -8.583508e-02, 2.172014e-02, -2.371466e-03),
    8: (0.0, -6.188089e-02, -1.376293e-02, 9.993203e-02, -1.776434e-01, 1.841311e-01, -1.049806e-01, 3.276377e-02, -5.282316e-03, 3.450721e-04),
    9: (-6.0, -6.111057e-02, -1.737701e-03, 4.210796e-02, -5.357525e-02, 4.314689e-02, -1.992599e-02, 5.121228e-03, -6.904365e-04, 3.841306e-05),
    10: (0.0, -4.790255e-02, -2.110406e-02, 2.77818e-02, -2.745452e-02, 1.630409e-02, -5.460821e-03, 1.023742e-03, -1.003743e-04, 4.007943e-06),
    11: (0.0, -9.157841e-02, 3.635774e-02, -1.920033e-02, 6.152359e-03, -8.422575e-04, -2.881454e-05, 2.266185e-05, -2.477601e-06, 8.927946e-08),
    12: (0.0, -2.91021e-01, 1.704165e-01, -6.164386e-02, 1.424323e-02, -2.130098e-03, 2.059452e-04, -1.247888e-05, 4.323906e-07, -6.55725e-09),
    13: (-10.58352, -1.090455e-01, 5.449575e-02, -1.594843e-02, 2.94643e-03, -3.658126e-04, 3.089347e-05, -1.704859e-06, 5.518661e-08, -7.898252e-10),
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
