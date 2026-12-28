"""US12158562B2/example-4: miniature camera lens, 7 elements, 6.67 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.67 / 1.88
HALF_FIELD = 42.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.8459, 0.6236, (1.535, 55.69)),  # 1
    (4.9834, 0.164, None),
    (0.0, 0.006, None),  # 3: stop
    (4.9844, 0.6349, (1.535, 55.69)),
    (-54.0131, 0.03, None),  # 5
    (18.9795, 0.2904, (1.661, 20.37)),
    (5.3012, 0.5517, None),
    (-350.3639, 0.4067, (1.535, 55.69)),
    (-17.2973, 0.544, None),
    (-9.4133, 0.4045, (1.661, 20.37)),  # 10
    (17.8083, 0.1939, None),
    (3.0377, 1.0919, (1.614, 25.59)),
    (8.9586, 0.9211, None),
    (5.528, 0.7798, (1.535, 55.69)),
    (2.2655, 0.5, None),  # 15
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.6426, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-2.183992, 5.303409e-03, -5.684648e-03, 6.085646e-03, -8.087221e-03, 5.866987e-03, -2.699885e-03, 7.59026e-04, -1.160529e-04, 7.335261e-06),
    2: (-46.20531, 2.645642e-02, -4.673712e-02, 4.011602e-02, -3.278603e-02, 2.089506e-02, -8.792323e-03, 2.274093e-03, -3.276773e-04, 2.009018e-05),
    4: (-82.4388, 6.687267e-02, -9.859679e-02, 1.043414e-01, -8.51801e-02, 5.119147e-02, -2.033792e-02, 4.972904e-03, -6.761482e-04, 3.895301e-05),
    5: (0.0, 1.636442e-02, -4.202854e-02, 4.94072e-02, -4.661136e-02, 3.553108e-02, -1.897679e-02, 6.270001e-03, -1.1305e-03, 8.461457e-05),
    6: (0.0, 9.933659e-03, -3.789334e-02, 5.358065e-02, -5.438734e-02, 4.182036e-02, -2.240283e-02, 7.59015e-03, -1.429565e-03, 1.131254e-04),
    7: (-1.83387, -1.404835e-03, 6.05393e-04, 8.006688e-04, 1.737492e-03, -2.04547e-03, 9.806823e-04, -1.577552e-04, -6.515208e-06, 2.979839e-06),
    8: (0.0, -1.666588e-02, -7.097783e-03, 1.093482e-02, -2.07589e-02, 2.168227e-02, -1.326963e-02, 4.815814e-03, -9.3677e-04, 7.428826e-05),
    9: (0.0, -1.418762e-02, 4.882106e-04, -3.555174e-03, -7.375904e-04, 2.850314e-03, -1.925184e-03, 6.819908e-04, -1.216918e-04, 8.312138e-06),
    10: (8.299506, -1.79212e-02, 1.873803e-02, -1.061897e-02, 3.008104e-03, -7.753468e-04, 2.926145e-04, -7.609424e-05, 9.663456e-06, -4.715106e-07),
    11: (0.0, -8.585353e-02, 5.268642e-02, -2.633837e-02, 9.609649e-03, -2.673123e-03, 5.529874e-04, -7.525028e-05, 5.741995e-06, -1.830912e-07),
    12: (-4.395762, -4.979382e-02, 2.532212e-02, -1.300536e-02, 4.513846e-03, -1.108947e-03, 1.894944e-04, -2.123832e-05, 1.386239e-06, -3.929167e-08),
    13: (3.934477, 4.996334e-03, -4.42302e-03, 4.140204e-04, 5.46649e-05, -2.070347e-05, 2.771803e-06, -2.019793e-07, 7.930913e-09, -1.312363e-10),
    14: (-4.344748, -7.032397e-02, 2.058949e-02, -4.864505e-03, 7.741966e-04, -7.770486e-05, 4.890175e-06, -1.880792e-07, 4.053402e-09, -3.760238e-11),
    15: (-6.368205, -3.156499e-02, 7.674427e-03, -1.385483e-03, 1.560335e-04, -1.121144e-05, 5.261991e-07, -1.581094e-08, 2.774647e-10, -2.162471e-12),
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
