"""US10606037B2/embodiment-3: miniature camera lens, 6 elements, 4.142 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.142 / 2.2
HALF_FIELD = 43.16

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.19, None),  # 1: stop
    (1.917, 0.446, (1.5449, 55.93)),
    (7.642, 0.04, None),
    (4.754, 0.215, (1.6613, 20.37)),
    (3.598, 0.456, None),  # 5
    (-4.587, 0.27, (1.9229, 18.9)),
    (-10.661, 0.113, None),
    (7.195, 0.411, (1.755, 52.32)),
    (-44.945, 0.69, None),
    (13.667, 0.642, (1.5352, 56.09)),  # 10
    (-2.221, 0.816, None),
    (-1.602, 0.25, (1.5352, 56.09)),
    (6.656, 0.141, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.072289, 8.4949e-04, -1.0532e-02, -7.7189e-03, -6.8493e-04, -1.0457e-02, 3.3219e-03, -1.0069e-04),
    3: (10.626, -6.0891e-02, 7.5898e-03, 3.0621e-02, -3.053e-02, -2.9063e-03, 7.8425e-03, -2.3353e-03),
    4: (-22.322, -2.2313e-02, 3.7531e-02, 2.3806e-02, 1.0156e-02, -4.9344e-03, -2.5025e-03, 1.1862e-03),
    5: (0.0, -3.0309e-03, -1.6338e-02, 1.3722e-01, -1.9885e-01, 1.4301e-01, -1.6034e-02, -1.1813e-02),
    6: (15.552, -3.0299e-02, -9.0187e-03, 2.167e-02, -1.1393e-02, -1.0548e-02, 7.2025e-03, 1.0325e-02),
    7: (63.829, -5.9745e-02, 3.7247e-02, 2.1194e-03, -9.8454e-03, 5.6745e-03, -2.269e-03, 1.5121e-03),
    8: (9.2205, -9.5059e-02, 4.1756e-02, -3.0935e-03, -1.2926e-03, 2.2975e-04, 1.2967e-04, -2.2734e-05),
    9: (0.0, -6.2564e-02, 5.5707e-03, -1.8126e-04, 2.3083e-03, -4.1455e-04, 2.2119e-04, -2.9813e-05),
    10: (-9.347, -3.0631e-02, 6.9792e-03, -4.1115e-03, 4.2348e-04, 2.8713e-06, 1.8869e-06, 2.202e-07),
    11: (-0.35403, 2.4916e-02, 4.4454e-03, -1.9272e-03, 3.9431e-04, -1.6073e-05, -1.7649e-06, -8.3763e-08),
    12: (-3.2201, -4.0139e-02, 7.4173e-03, 1.2063e-04, -5.5668e-05, -5.2296e-06, 1.1662e-06, -6.0655e-08),
    13: (3.4651, -2.9177e-02, 2.9042e-03, -2.3131e-04, 8.767e-06, -4.5852e-06, 7.5637e-07, -3.9535e-08),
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
