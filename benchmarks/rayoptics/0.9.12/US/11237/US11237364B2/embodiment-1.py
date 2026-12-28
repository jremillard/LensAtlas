"""US11237364B2/embodiment-1: miniature camera lens, 6 elements, 3.821 mm, f/2.41. RayOptics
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
EPD = 3.821 / 2.41
HALF_FIELD = 39.74

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.198, None),  # 1: stop
    (1.385, 0.335, (1.5439, 55.95)),
    (1.631, 0.061, None),
    (1.45, 0.275, (1.5439, 55.95)),
    (2.144, 0.189, None),  # 5
    (17.961, 0.4, (1.5439, 55.95)),
    (-1.914, 0.222, None),
    (-1.221, 0.338, (1.6713, 19.24)),
    (-3.181, 0.202, None),
    (-5.03, 0.643, (1.6713, 19.24)),  # 10
    (-1.95, 0.535, None),
    (4.266, 0.356, (1.6397, 23.53)),
    (1.358, 0.153, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.715, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.4069, -9.6727e-02, 5.953e-02, -4.8589e-01, 3.8949e-01, -2.0177e-01, 2.667e-01, -8.2431e-01, 0.0, 0.0),
    3: (0.0, -2.22e-01, 7.2345e-02, -2.5372e-01, 8.086e-02, -1.8525e-02, -3.8216e-04, -1.0794e-03, 0.0, 0.0),
    4: (0.0, -2.7205e-01, -2.9269e-02, -1.5187e-01, 2.8953e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.4977e-01, 7.6473e-02, -1.0827e+00, 2.2894e+00, -1.4523e+00, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -1.4157e-01, 2.1539e-01, -1.1665e+00, 1.3747e+00, 5.1081e-01, -1.4587e+00, 0.0, 0.0, 0.0),
    7: (1.32, 8.1917e-02, -6.3248e-01, 3.0493e+00, -7.5919e+00, 9.2916e+00, -4.5642e+00, 0.0, 0.0, 0.0),
    8: (0.79747, 3.3002e-01, -1.3005e+00, 5.248e+00, -1.0648e+01, 1.0382e+01, -3.7742e+00, 0.0, 0.0, 0.0),
    9: (0.0, 3.1574e-01, -1.7132e+00, 3.8447e+00, -4.353e+00, 1.9251e+00, 1.7692e-01, -2.5511e-01, 0.0, 0.0),
    10: (0.0, 3.8166e-01, -2.3523e+00, 7.1913e+00, -1.6975e+01, 2.7995e+01, -2.9216e+01, 1.7638e+01, -5.366e+00, 5.7974e-01),
    11: (0.49215, 2.4217e-01, -7.2967e-01, 1.2662e+00, -1.6424e+00, 1.5666e+00, -9.9797e-01, 3.9645e-01, -8.8445e-02, 8.4331e-03),
    12: (0.0, -2.5816e-01, -1.2064e-01, 2.161e-01, -1.1772e-01, 3.4925e-02, -5.8654e-03, 5.1536e-04, -2.0745e-05, 4.5825e-07),
    13: (-1.8721, -3.6727e-01, 2.3327e-01, -1.1308e-01, 3.9886e-02, -9.7199e-03, 1.5505e-03, -1.5226e-04, 8.3543e-06, -1.9816e-07),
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
