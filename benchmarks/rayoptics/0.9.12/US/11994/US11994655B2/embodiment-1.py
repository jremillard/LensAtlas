"""US11994655B2/embodiment-1: miniature camera lens, 9 elements, 7.661 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 7.661 / 1.6
HALF_FIELD = 38.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.945, None),  # 1: stop
    (3.418, 0.777, (1.5444, 55.82)),
    (4.066, 0.193, None),
    (3.84, 0.634, (1.5444, 55.82)),
    (13.249, 0.419, None),  # 5
    (14.351, 0.3, (1.661, 20.53)),
    (6.49, 0.627, None),
    (-18.054, 0.591, (1.5444, 55.82)),
    (-6.983, 0.04, None),
    (-45.757, 0.893, (1.5661, 37.71)),  # 10
    (-7.82, 0.081, None),
    (-5.2, 0.4, (1.661, 20.53)),
    (-11.016, 0.61, None),
    (-16.765, 0.61, (1.5444, 55.82)),
    (-7.081, 0.18, None),  # 15
    (11.983, 1.13, (1.5661, 37.71)),
    (-65.689, 0.973, None),
    (-4.447, 0.5, (1.5346, 55.69)),
    (8.886, 0.6, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.245, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1392, 3.0183e-03, -6.0186e-05, 1.1548e-04, -1.4939e-05, 6.6827e-07, 7.8071e-08, 6.7999e-10),
    3: (-6.795, 3.615e-03, -3.0975e-03, 9.5856e-04, -1.7668e-04, 2.1209e-05, -1.4184e-06, 4.8005e-08),
    4: (-5.6219, 3.7388e-03, -3.1473e-03, 4.2573e-04, 3.15e-05, -1.9377e-05, 2.8556e-06, -1.4106e-07),
    5: (-17.302, 1.0946e-04, -1.2938e-03, 4.9095e-05, 1.1944e-04, -4.6304e-05, 7.4617e-06, -4.4769e-07),
    6: (-48.828, -3.1377e-03, -1.4602e-03, 1.1644e-03, -3.9225e-04, 5.7004e-05, -1.7083e-06, -2.3372e-07),
    7: (-0.71095, -1.0619e-03, -1.3082e-03, 1.317e-03, -4.7587e-04, 8.593e-05, -5.6407e-06, 2.2637e-08),
    8: (26.284, 1.3335e-04, -9.8024e-04, -3.7395e-04, 2.3245e-04, -1.96e-05, -2.9713e-06, 4.0973e-07),
    9: (-2.9292, 1.5585e-02, -1.5322e-02, 6.3122e-03, -1.5523e-03, 2.6371e-04, -2.6915e-05, 1.1378e-06),
    10: (99.0, 1.1098e-02, -1.3725e-02, 5.892e-03, -1.4035e-03, 1.9575e-04, -1.4798e-05, 4.5826e-07),
    11: (4.228, 1.3708e-04, -1.2074e-03, 3.6166e-04, -1.0516e-04, 1.3409e-05, -5.0706e-07, -6.3226e-09),
    12: (-5.6943, 4.1821e-03, -7.2781e-04, -4.0982e-04, 1.4074e-04, -1.4839e-05, 3.9278e-07, 1.1295e-08),
    13: (2.0121, 7.9452e-04, 1.0844e-03, -1.0948e-03, 3.1614e-04, -4.0683e-05, 2.4408e-06, -5.5175e-08),
    14: (12.796, -1.3247e-03, 1.0935e-03, -5.248e-04, 9.9216e-05, -8.9074e-06, 3.6011e-07, -4.7609e-09),
    15: (-5.306, 1.1596e-03, -2.8443e-04, 9.8776e-05, -1.4818e-05, 1.2514e-06, -5.6786e-08, 1.0317e-09),
    16: (-68.623, -4.7916e-04, -5.2201e-04, 6.0896e-05, -6.3211e-06, 4.9594e-07, -1.9154e-08, 2.6908e-10),
    17: (-39.105, -1.97e-03, 8.9242e-04, -2.2769e-04, 2.4961e-05, -1.4609e-06, 4.4572e-08, -5.5074e-10),
    18: (-1.0382, -8.0981e-04, 2.3876e-04, -2.5907e-05, 2.4168e-06, -1.2387e-07, 3.3184e-09, -3.7025e-11),
    19: (-9.2539, -1.6058e-03, -2.7061e-04, 4.3447e-05, -2.8776e-06, 1.0039e-07, -1.8577e-09, 1.4402e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
