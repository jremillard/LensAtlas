"""US11347031B2/embodiment-2: miniature camera lens, 6 elements, 4.504 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 4.504 / 2.4
HALF_FIELD = 35.16

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.8, None),  # 1: stop
    (-3.326, 0.25, (1.5439, 55.95)),
    (-2.626, 0.302, None),
    (1.873, 0.424, (1.5352, 56.12)),
    (2.629, 0.327, None),  # 5
    (6.774, 0.465, (1.5439, 55.95)),
    (-3.991, 0.194, None),
    (-1.302, 0.431, (1.6713, 19.24)),
    (-7.191, 0.035, None),
    (5.088, 0.3, (1.615, 25.92)),  # 10
    (-2.921, 1.911, None),
    (-3.959, 0.3, (1.5439, 55.95)),
    (8.596, 0.051, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.69, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-4.0, 1.0545e-01, -1.6077e-03, -1.087e-02, 2.6222e-02, -2.7061e-02, 1.3886e-02, -2.7271e-03, 0.0, 0.0),
    3: (0.0, 1.8185e-01, -4.7887e-02, 4.17e-02, 1.0073e-02, -4.7235e-02, 3.7938e-02, -9.5484e-03, 0.0, 0.0),
    4: (0.0, 7.6184e-03, -1.6817e-02, 1.7843e-02, -3.2778e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.5857e-01, 7.5924e-02, -6.975e-02, 5.0071e-02, -1.1421e-02, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -1.3664e-01, -5.3238e-02, 4.2107e-02, -6.123e-02, 8.3993e-02, -3.8087e-02, 0.0, 0.0, 0.0),
    7: (0.0, -1.0966e-01, -1.4476e-01, 2.7497e-01, -2.6618e-01, 1.4355e-01, -3.5095e-02, 0.0, 0.0, 0.0),
    8: (0.0, 1.5887e-01, -3.0141e-01, 7.1828e-01, -9.1288e-01, 6.0659e-01, -1.9188e-01, 2.4831e-02, 0.0, 0.0),
    9: (0.0, -1.2491e-01, -3.0036e-01, 9.1057e-01, -1.1162e+00, 7.0845e-01, -2.3023e-01, 3.1604e-02, 0.0, 0.0),
    10: (0.0, -2.1304e-01, -7.9219e-02, -6.1576e-02, 6.2302e-01, -7.4689e-01, 3.6323e-01, -6.5247e-02, 0.0, 0.0),
    11: (0.0, 6.7336e-02, 1.7158e-02, -4.2727e-01, 8.6789e-01, -7.0771e-01, 2.6893e-01, -3.9633e-02, 0.0, 0.0),
    12: (0.0, -1.7651e-02, -6.6455e-02, 7.5902e-02, -4.804e-02, 2.0718e-02, -5.9994e-03, 1.0864e-03, -1.0913e-04, 4.6016e-06),
    13: (0.0, -9.0431e-03, -6.2632e-02, 5.6511e-02, -2.9123e-02, 9.6791e-03, -2.0887e-03, 2.8183e-04, -2.1634e-05, 7.2377e-07),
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
