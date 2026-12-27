"""US11215791B2/example-9: wide-angle lens, 6 elements, 2.74 mm, f/2. RayOptics 0.9.12.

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
EPD = 2.74 / 2
HALF_FIELD = 58.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (350.0, 0.3948, (1.535, 55.66)),  # 1
    (14.4277, 0.6324, None),
    (0.0, 0.0604, None),  # 3: stop
    (4.1974, 0.2866, (1.661, 20.37)),
    (3.419, 0.1015, None),  # 5
    (12.388, 0.6887, (1.535, 55.66)),
    (-1.8414, 0.0334, None),
    (2.6768, 0.3055, (1.661, 20.37)),
    (1.9768, 0.4174, None),
    (-2.9619, 1.0541, (1.535, 55.66)),  # 10
    (-0.9015, 0.026, None),
    (1.9223, 0.5523, (1.661, 20.37)),
    (0.7758, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.6385, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 8.403664e-02, -2.594545e-02, 4.482584e-03, 1.909312e-03, -1.442374e-03, 1.4951e-04, 0.0, 0.0, 0.0),
    2: (0.0, 1.237257e-01, -2.598836e-02, -8.14701e-02, 1.554892e-01, -1.316255e-01, 4.923703e-02, -6.70346e-03, 0.0, 0.0),
    4: (0.0, -5.119931e-02, -1.999341e-01, 8.939079e-01, -3.080339e+00, 4.914155e+00, -3.189719e+00, 0.0, 0.0, 0.0),
    5: (0.0, -4.584659e-02, -9.113064e-02, -3.82752e-02, 4.854759e-01, -1.099505e+00, 1.066126e+00, -4.10369e-01, 0.0, 0.0),
    6: (0.0, -2.10577e-02, -8.57197e-02, 2.700828e-02, 1.712837e-01, -1.48427e-01, 4.031314e-02, 0.0, 0.0, 0.0),
    7: (0.02375025, -5.394049e-02, 2.312208e-03, 2.188095e-02, -5.50185e-02, 3.297727e-02, 7.447726e-02, -1.093168e-01, 4.587995e-02, 0.0),
    8: (0.0, -9.539072e-02, -2.674524e-02, 5.405046e-02, -2.717433e-02, 2.715267e-02, -3.546557e-02, 1.994236e-02, -4.068949e-03, 0.0),
    9: (0.0, -5.985412e-02, -7.590253e-02, 9.030604e-02, -3.901441e-02, -4.332825e-04, 6.399518e-03, -2.245874e-03, 2.54066e-04, 0.0),
    10: (0.0, 1.135954e-01, -8.437317e-02, 6.025801e-02, -2.207866e-02, 4.573021e-03, -7.469059e-04, 1.090259e-04, -7.970359e-06, 0.0),
    11: (-3.390136, -2.370829e-02, -6.699484e-02, 1.17616e-01, -1.082053e-01, 6.298274e-02, -2.154826e-02, 4.182308e-03, -4.282907e-04, 1.803449e-05),
    12: (-0.4399879, -1.3955e-01, 3.6387e-02, -1.836606e-02, 8.503338e-03, -2.670608e-03, 5.334069e-04, -7.19952e-05, 6.925251e-06, -3.559254e-07),
    13: (-4.404649, -2.574751e-02, -1.347042e-02, 1.283185e-02, -5.710327e-03, 1.59139e-03, -2.871492e-04, 3.236807e-05, -2.068651e-06, 5.727447e-08),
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
