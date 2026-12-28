"""US10641994B2/embodiment-3: miniature camera lens, 6 elements, 3.772 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 3.772 / 1.9
HALF_FIELD = 42.96

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.189, None),  # 1: stop
    (2.141, 0.232, (1.6997, 38)),
    (3.066, 0.098, None),
    (5.436, 0.857, (2.0996, 55.9)),
    (44.795, 0.04, None),  # 5
    (6.392, 0.226, (1.7293, 23.5)),
    (2.865, 0.193, None),
    (10.842, 0.348, (1.5699, 55.8)),
    (-9.427, 0.385, None),
    (-4.455, 0.295, (1.746, 21.4)),  # 10
    (-12.561, 0.337, None),
    (1.141, 0.69, (1.533, 55.7)),
    (1.01893, 0.494, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.49, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.31299, -1.6786607e-02, 9.308066e-03, -1.8151555e-02, 8.857093e-03, -1.2869596e-02, 3.260505e-03, 1.34e-04),
    3: (2.9869, -2.6897984e-02, -5.0468875e-02, 4.3377377e-02, 6.662644e-03, -1.3920017e-02, 2.217506e-03, -2.880286e-03),
    4: (-0.7641, 1.4826554e-02, -3.5795775e-02, 6.282858e-03, 4.3337538e-02, -2.3544868e-02, -1.064065e-03, -2.1248e-05),
    5: (1246.9, -1.4360986e-02, 9.859669e-03, -1.2846802e-01, 7.4672054e-02, 1.5006086e-02, -1.4512337e-02, 3.53144e-04),
    6: (10.599, -1.1910475e-01, 4.392826e-03, -3.6460108e-02, -3.1639894e-02, 8.6902322e-02, -3.1235771e-02, 6.96949e-05),
    7: (-13.287, -1.1369791e-02, 4.1835507e-02, -1.2081716e-01, 1.9642329e-01, -1.3089129e-01, 3.2067961e-02, 7.03119e-04),
    8: (39.792, -2.6971492e-02, -1.3443911e-02, 7.0607345e-02, -5.56176e-02, 7.08666e-04, 2.6777429e-02, -1.2728117e-02),
    9: (13.211, -1.8211663e-02, -6.2273533e-02, 1.3135616e-01, -9.6933648e-02, 4.1613539e-02, -7.243027e-03, -5.91e-05),
    10: (-48.319, 1.0610021e-01, -2.9832916e-01, 3.9580439e-01, -4.3751873e-01, 3.0510089e-01, -1.16e-01, 1.78e-02),
    11: (-83.905, -1.0728536e-01, 2.0484792e-01, -2.6279674e-01, 1.7459845e-01, -6.5182465e-02, 1.2646462e-02, -1e-03),
    12: (-6.1688, -1.0728536e-01, 2.9222643e-02, -3.489008e-03, 3.29482e-05, 4.66605e-05, 2.81722e-06, -1e-06),
    13: (-4.0194, -1.3020282e-01, 1.6538963e-02, -2.709631e-03, 1.87e-04, 2.63e-06, -7.52e-07, 7.25e-09),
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
