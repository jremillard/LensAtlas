"""US11543624B2/embodiment-2: miniature camera lens, 6 elements, 3.398 mm, f/2.35. RayOptics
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
EPD = 3.398 / 2.35
HALF_FIELD = 43.555

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.06, None),  # 1: stop
    (2.726, 0.293, (1.5445, 55.99)),
    (6.321, 0.201, None),
    (-18.904, 0.372, (1.5445, 55.99)),
    (-19.47, 0.095, None),  # 5
    (-9.056, 0.584, (1.6613, 20.37)),
    (34.159, 0.098, None),
    (-9.939, 0.594, (1.5352, 56.09)),
    (-1.817, 0.454, None),
    (-0.864, 0.218, (1.6713, 19.24)),  # 10
    (-1.044, 0.061, None),
    (1.138, 0.771, (1.5352, 56.09)),
    (1.092, 1.587, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (11.832, 5.3926e-02, -2.2089e-01, 1.3688e+00, -2.0277e+00, -8.4325e+00, 3.0099e+01, -2.793e+01, 0.0, 0.0),
    3: (77.633, 1.4231e-01, 2.187e-01, -7.568e-01, 9.8484e-01, 2.1727e-01, 1.2013e+00, -8.2164e+00, 0.0, 0.0),
    4: (625.54, 3.6653e-02, -8.1728e-02, -3.0428e-02, -3.6521e-01, -2.4643e-01, 2.9922e+00, -6.6991e+00, 0.0, 0.0),
    5: (111.56, -1.2771e-01, -1.5361e-01, -1.082e-01, 1.389e-01, -9.1608e-02, 2.7149e-01, 2.3067e-02, 0.0, 0.0),
    6: (115.79, -1.5462e-01, -1.6758e-01, -7.5239e-02, 1.3377e-01, 4.0808e-03, -8.7963e-02, 6.4436e-01, 0.0, 0.0),
    7: (-8905.8, -5.0329e-02, -6.8765e-02, -2.0444e-02, 2.1819e-02, 5.8324e-03, -4.3672e-02, 3.2715e-02, 0.0, 0.0),
    8: (-80.332, -9.2685e-02, 2.6489e-02, 1.2101e-03, -4.5933e-02, -2.4857e-02, 8.7707e-02, -1.4674e-02, -2.9662e-03, -4.9854e-03),
    9: (1.1001, -1.3775e-01, 5.9495e-02, 1.5879e-02, -3.2016e-03, 4.2881e-03, 3.6656e-03, 1.5207e-04, 1.0644e-03, 1.464e-03),
    10: (-4.4945, 5.9752e-03, -9.9697e-03, 1.0593e-02, 5.2447e-04, -4.459e-03, -1.7408e-03, 1.7925e-03, -4.5339e-05, -1.0474e-04),
    11: (-4.2647, 5.8233e-02, -1.0702e-02, -8.3088e-04, 3.6146e-04, 1.9548e-04, 4.2436e-05, -2.4221e-05, -1.2242e-06, -1.5273e-06),
    12: (-3.1691, -4.8162e-02, 6.5651e-03, 1.2088e-04, -1.9864e-05, -4.0033e-06, -2.4666e-06, 4.6296e-07, 8.0414e-09, -4.0011e-09),
    13: (-2.8545, -4.0526e-02, 8.3141e-03, -9.8755e-04, 5.8208e-05, 4.405e-07, -2.3902e-08, -2.5948e-08, -3.9963e-10, 1.225e-10),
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
