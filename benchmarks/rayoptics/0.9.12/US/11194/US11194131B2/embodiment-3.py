"""US11194131B2/embodiment-3: miniature camera lens, 7 elements, 4.2 mm, f/1.66. RayOptics 0.9.12.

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
EPD = 4.2 / 1.66
HALF_FIELD = 39.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.422, None),  # 1: stop
    (1.909, 0.689, (1.5441, 55.93)),
    (7.733, 0.073, None),
    (23.225, 0.25, (1.5441, 55.93)),
    (4.886, 0.074, None),  # 5
    (2.013, 0.228, (1.6713, 19.24)),
    (2.269, 0.387, None),
    (48.753, 0.634, (1.5441, 55.93)),
    (-6.037, 0.191, None),
    (-2.046, 0.315, (2.102, 16.79)),  # 10
    (-2.501, 0.072, None),
    (3.034, 0.574, (1.5441, 55.93)),
    (3.962, 0.54, None),
    (4.093, 0.697, (2.022, 29.06)),
    (2.161, 0.3, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.266, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.2469, -2.2384e-03, 3.1897e-03, -4.3502e-03, 0.0, 0.0, 0.0, 0.0),
    3: (6.6135, -2.416e-02, -6.6126e-03, 6.2525e-03, 0.0, 0.0, 0.0, 0.0),
    4: (10.0, 1.5974e-02, -2.5275e-02, 2.1438e-02, -6.0035e-03, 0.0, 0.0, 0.0),
    5: (-4.1436, -6.841e-02, 5.1862e-02, -4.6505e-02, 1.2389e-02, 0.0, 0.0, 0.0),
    6: (-10.0, 1.7167e-02, -1.024e-01, 4.5327e-02, 3.4345e-03, 0.0, 0.0, 0.0),
    7: (2.1521, -5.264e-02, -6.9002e-02, 3.5804e-02, 0.0, 0.0, 0.0, 0.0),
    8: (10.0, -7.5895e-03, -2.4931e-02, 2.1142e-02, -2.3349e-02, 5.3684e-03, 0.0, 0.0),
    9: (5.7628, -1.1457e-01, 6.6983e-02, -3.6386e-02, 5.0709e-03, 1.336e-03, 0.0, 0.0),
    10: (0.62791, -1.2995e-01, 2.2462e-01, -1.9011e-01, 1.0683e-01, -2.9315e-02, 2.8443e-03, 0.0),
    11: (-4.1275, -1.2143e-01, 1.3971e-01, -1.1215e-01, 5.9478e-02, -1.5943e-02, 1.6053e-03, 0.0),
    12: (0.70816, -9.884e-03, -2.7277e-02, 5.2702e-03, -1.6266e-03, 5.1545e-04, -5.256e-05, 0.0),
    13: (0.21157, 3.0928e-02, -2.8916e-02, 5.3897e-03, 3.5517e-05, -1.7565e-04, 2.5869e-05, -1.1878e-06),
    14: (0.23775, -1.3577e-01, 4.0041e-02, -6.7927e-03, 7.1968e-04, -4.8373e-05, 2.0467e-06, -4.6417e-08),
    15: (-0.59986, -1.5962e-01, 6.0336e-02, -1.8263e-02, 3.4614e-03, -3.7901e-04, 2.1959e-05, -5.2408e-07),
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
