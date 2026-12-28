"""US10409039B2/embodiment-3: miniature camera lens, 6 elements, 3.816 mm, f/2.15. RayOptics
0.9.12.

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
EPD = 3.816 / 2.15
HALF_FIELD = 37.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (2.886, 0.23, (1.7618, 26.61)),
    (1.782, 0.03, None),
    (1.67, 0.595, (1.5445, 55.99)),
    (-4.554, 0.634, None),  # 5
    (-10.574, 0.226, (2.0018, 19.32)),
    (-19.985, 0.374, None),
    (-1.262, 0.35, (1.6713, 19.24)),
    (-1.76, 0.03, None),
    (2.707, 0.897, (1.5352, 56.09)),  # 10
    (-2.137, 0.418, None),
    (-2.562, 0.25, (1.5352, 56.09)),
    (1.812, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-42.575, 7.8786e-02, -2.8014e-01, 2.214e-01, 2.2319e-02, -1.5901e-01, 3.9272e-02, 3.1366e-02),
    3: (-13.054, -2.6426e-02, -6.7119e-02, 4.2763e-02, 2.8678e-02, -2.3137e-03, -7.747e-02, 4.8177e-02),
    4: (-9.3982, 7.8482e-03, 4.1423e-02, -2.7989e-02, 3.8848e-02, -7.9127e-03, -3.7635e-02, 2.3373e-02),
    5: (-1.4282, -5.4805e-02, 2.606e-02, -1.2327e-02, -1.5798e-02, 6.3961e-02, -5.7762e-02, 1.9366e-02),
    6: (-53.63, -2.3965e-01, 7.8332e-02, 4.9952e-02, -1.0391e-01, 1.7042e-02, 6.1594e-02, -2.5392e-02),
    7: (217.47, -2.2657e-01, 1.4203e-01, -5.8637e-02, -7.662e-03, 5.3738e-03, 2.5933e-03, 2.2933e-03),
    8: (-0.0908, 2.103e-01, -3.5869e-02, 2.4712e-02, -1.3499e-02, -6.2453e-03, 3.3501e-03, 2.3222e-03),
    9: (-5.9798, -1.2598e-02, 1.7865e-02, -4.9006e-04, -1.6039e-03, 2.5539e-04, 3.8851e-04, -1.2354e-04),
    10: (-0.18415, -4.7299e-02, 1.2675e-02, -6.1895e-03, 1.1442e-03, -3.5973e-04, 1.4659e-04, -3.006e-05),
    11: (-2.2565, 1.2336e-01, -4.2523e-02, 4.9237e-03, 2.7347e-04, -9.2918e-05, -1.8787e-05, 3.8106e-06),
    12: (-12.054, -6.2666e-02, 8.8376e-03, 1.3937e-03, -6.7257e-05, -2.0324e-05, -5.2778e-06, 6.0464e-07),
    13: (-8.4892, -4.5914e-02, 1.0109e-02, -1.3374e-03, 5.6651e-05, 4.4658e-06, 2.5415e-07, -8.9259e-08),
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
