"""US11892603B2/embodiment-2: miniature camera lens, 8 elements, 8.081 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 8.081 / 2.4
HALF_FIELD = 20.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.443, None),  # 1: stop
    (3.222, 0.566, (1.5444, 55.82)),
    (14.507, 0.14, None),
    (6.177, 0.232, (1.661, 20.53)),
    (3.818, 0.377, None),  # 5
    (3.701, 0.841, (1.5444, 55.82)),
    (11.952, 0.791, None),
    (-7.416, 0.73, (1.64, 23.54)),
    (-171.152, 0.07, None),
    (2.866, 0.271, (1.5661, 37.71)),  # 10
    (3.124, 0.811, None),
    (-10.151, 0.452, (1.5444, 55.82)),
    (-9.44, 0.377, None),
    (-8.57, 0.567, (1.661, 20.53)),
    (-5.906, 0.884, None),  # 15
    (-10.404, 0.258, (1.5346, 55.69)),
    (6.189, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.599, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.23194, -1.8567e-03, -3.4157e-04, 2.5147e-04, 1.6182e-05, -1.8348e-04, 1.6644e-04, -7.1167e-05, 1.5883e-05, -1.4661e-06),
    3: (53.684, -1.5928e-03, -5.7468e-03, 1.0821e-02, -1.0308e-02, 6.0341e-03, -2.2278e-03, 5.0463e-04, -6.2599e-05, 3.0412e-06),
    4: (-2.3344, 3.4026e-03, -1.434e-02, 2.3846e-02, -2.2421e-02, 1.3326e-02, -5.114e-03, 1.2404e-03, -1.7404e-04, 1.0727e-05),
    5: (-0.75307, 2.0653e-03, -1.2786e-02, 2.0219e-02, -1.8265e-02, 1.0613e-02, -3.9752e-03, 9.3381e-04, -1.2807e-04, 7.9649e-06),
    6: (0.66764, -4.1869e-03, -1.8521e-03, 4.1317e-03, -1.9467e-03, 4.7956e-04, 1.1151e-04, -1.1674e-04, 3.0088e-05, -2.7667e-06),
    7: (-21.71, -1.1861e-02, -1.1701e-03, 3.285e-03, -1.4315e-03, 6.79e-04, -2.7163e-04, 8.0981e-05, -1.8778e-05, 1.9253e-06),
    8: (2.0403, 7.3425e-03, -1.4947e-02, 1.5492e-02, -1.2528e-02, 9.1153e-03, -4.9573e-03, 1.7135e-03, -3.3699e-04, 2.8567e-05),
    9: (99.0, -1.5389e-02, -1.3733e-03, 2.2436e-02, -3.8363e-02, 3.6198e-02, -2.0188e-02, 6.6761e-03, -1.2181e-03, 9.4475e-05),
    10: (-18.708, 1.3113e-02, -9.282e-02, 1.3725e-01, -1.4319e-01, 1.0173e-01, -4.6176e-02, 1.2801e-02, -1.9742e-03, 1.285e-04),
    11: (-23.474, 4.4379e-02, -1.0829e-01, 1.4039e-01, -1.2894e-01, 8.3137e-02, -3.5225e-02, 9.3024e-03, -1.3869e-03, 8.8743e-05),
    12: (25.143, 5.7089e-03, -2.7819e-02, 1.7127e-02, -4.8787e-03, -6.4715e-04, 3.1185e-04, 2.8679e-04, -1.628e-04, 2.3446e-05),
    13: (17.009, 1.6467e-02, -4.356e-02, 2.5173e-02, -7.0227e-03, -1.6067e-04, 5.3815e-04, -7.2593e-05, -1.5141e-05, 3.2477e-06),
    14: (17.057, -7.285e-03, -3.3362e-02, 1.9667e-02, -1.0867e-02, 6.6712e-03, -3.2596e-03, 9.936e-04, -1.6727e-04, 1.2013e-05),
    15: (4.6907, -1.0219e-02, -1.5074e-02, 8.0531e-03, -3.1932e-03, 1.198e-03, -3.7333e-04, 7.6564e-05, -8.8231e-06, 4.4008e-07),
    16: (13.755, -6.6382e-02, 3.0467e-02, -1.2079e-02, 3.9728e-03, -9.0775e-04, 1.2786e-04, -9.3858e-06, 2.153e-07, 5.9265e-09),
    17: (-37.809, -5.4015e-02, 2.5998e-02, -1.0655e-02, 3.3552e-03, -7.7525e-04, 1.2421e-04, -1.2933e-05, 7.8557e-07, -2.1077e-08),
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
