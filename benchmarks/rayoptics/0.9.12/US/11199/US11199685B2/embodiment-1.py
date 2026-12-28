"""US11199685B2/embodiment-1: miniature camera lens, 7 elements, 4.2 mm, f/1.66. RayOptics 0.9.12.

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
    (0.0, -0.381, None),  # 1: stop
    (1.921, 0.469, (1.5441, 55.93)),
    (2.656, 0.208, None),
    (3.522, 0.396, (1.713, 53.83)),
    (12.455, 0.06, None),  # 5
    (4.478, 0.228, (1.6713, 19.24)),
    (2.921, 0.504, None),
    (-102.814, 0.407, (1.5441, 55.93)),
    (-3.529, 0.112, None),
    (-2.007, 0.27, (1.6354, 23.97)),  # 10
    (-3.195, 0.156, None),
    (2.275, 0.486, (1.5441, 55.93)),
    (2.066, 0.396, None),
    (2.253, 0.863, (1.5348, 55.69)),
    (1.823, 0.4, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.335, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.2396, -1.1411e-02, -2.3215e-03, -3.4917e-03, 6.3393e-04, -1.1541e-03, 0.0, 0.0),
    3: (-4.6517, 7.8545e-03, -2.7271e-02, 1.1255e-02, -1.2891e-02, 6.1325e-03, 0.0, 0.0),
    4: (-9.6075, -1.6701e-02, -1.774e-02, -3.3942e-02, 3.4173e-02, -6.8075e-03, 0.0, 0.0),
    5: (-10.0, -1.1574e-01, 7.2547e-02, -5.072e-02, 2.4822e-02, -5.4283e-03, 0.0, 0.0),
    6: (-7.7071, -1.2513e-01, 1.2695e-01, -4.7369e-02, -1.2162e-02, 8.7099e-03, 0.0, 0.0),
    7: (1.47, -4.5569e-02, 2.4348e-02, 4.0541e-02, -9.2842e-02, 7.1773e-02, -2.7273e-02, 5.1644e-03),
    8: (-10.0, -9.3753e-03, 1.5008e-02, -1.3327e-01, 1.9949e-01, -1.646e-01, 6.4733e-02, -8.6581e-03),
    9: (-22.221, -1.4596e-02, 7.4246e-02, -2.5685e-01, 2.9432e-01, -1.767e-01, 5.4978e-02, -6.7858e-03),
    10: (-0.6757, 1.1713e-01, -1.0636e-01, -1.9955e-03, 9.8644e-02, -7.0959e-02, 2.0345e-02, -2.1898e-03),
    11: (1.6941, 1.5976e-02, -1.019e-01, 1.3068e-01, -7.3586e-02, 2.5627e-02, -5.1835e-03, 4.4185e-04),
    12: (-0.9872, -7.7795e-02, 2.1144e-03, 8.1461e-03, -8.0788e-03, 2.9908e-03, -4.5818e-04, 2.4797e-05),
    13: (-10.0, 2.9434e-02, -2.2372e-02, 5.58e-03, -5.6301e-04, -1.6262e-05, 7.3324e-06, -3.8227e-07),
    14: (-0.48977, -1.7401e-01, 6.0746e-02, -1.1534e-02, 1.0767e-03, -3.5637e-05, -8.9867e-07, 5.04e-08),
    15: (-0.70471, -1.2782e-01, 3.7014e-02, -9.0202e-03, 1.4973e-03, -1.6619e-04, 1.0957e-05, -3.1601e-07),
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
