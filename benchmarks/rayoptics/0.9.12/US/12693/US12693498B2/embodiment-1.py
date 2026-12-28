"""US12693498B2/embodiment-1: miniature camera lens, 7 elements, 8.41 mm, f/1.75. RayOptics 0.9.12.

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
EPD = 8.41 / 1.75
HALF_FIELD = 42.795

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.387, None),  # 1: stop
    (3.537, 1.425, (1.4959, 81.65)),
    (10.586, 0.332, None),
    (12.877, 0.317, (1.67, 19.39)),
    (10.525, 0.728, None),  # 5
    (-56.663, 0.333, (1.67, 19.39)),
    (52.463, 0.035, None),
    (37.54, 0.727, (1.5444, 55.82)),
    (-52.061, 0.856, None),
    (10.462, 0.563, (1.5661, 37.71)),  # 10
    (7.017, 0.325, None),
    (4.543, 0.643, (1.5444, 55.82)),
    (-32.985, 1.129, None),
    (7.87, 0.601, (1.5346, 55.69)),
    (2.418, 0.35, None),  # 15
    (0.0, 0.31, (1.5168, 64.17)),
    (0.0, 1.407, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (0.0073239, -1.2808e-03, 3.693e-03, -4.5818e-03, 3.0114e-03, -1.1707e-03, 2.7749e-04, -3.9471e-05, 3.0979e-06, -1.033e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.46554, -1.9779e-03, -2.4141e-03, 3.6313e-03, -2.963e-03, 1.4107e-03, -4.0406e-04, 6.89e-05, -6.4529e-06, 2.5512e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-0.57425, -6.1169e-03, 1.9676e-03, -1.8357e-03, 1.6944e-03, -8.3504e-04, 2.505e-04, -4.4798e-05, 4.4039e-06, -1.8348e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.76343, -4.3008e-03, 2.787e-03, -3.77e-03, 3.8936e-03, -2.2975e-03, 8.3099e-04, -1.8011e-04, 2.1484e-05, -1.0801e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-181.71, -5.7706e-03, -4.788e-03, 2.059e-03, -1.4564e-03, 7.024e-04, -2.1551e-04, 3.9835e-05, -3.8828e-06, 1.4887e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (26.957, 4.529e-03, -1.3319e-02, 6.5639e-03, -2.4505e-03, 6.8011e-04, -1.2827e-04, 1.4104e-05, -6.4407e-07, -2.0983e-09, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (23.348, 1.4308e-03, -8.5216e-03, 2.5823e-03, 4.0793e-04, -4.5789e-04, 1.3574e-04, -2.1442e-05, 1.8368e-06, -6.6553e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-119.11, -1.1393e-02, 1.9726e-03, -1.7526e-03, 9.031e-04, -2.7234e-04, 5.1649e-05, -5.9495e-06, 3.5825e-07, -7.5898e-09, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-2.027, -1.6937e-02, 1.3327e-03, 3.0334e-03, -2.2593e-03, 7.3333e-04, -7.9484e-05, -3.0151e-05, 1.5568e-05, -3.522e-06, 4.8629e-07, -4.3206e-08, 2.416e-09, -7.7445e-11, 1.0846e-12),
    11: (-1.1829, -1.9498e-02, -1.6145e-02, 1.511e-02, -7.3072e-03, 2.42e-03, -5.8265e-04, 1.0333e-04, -1.3514e-05, 1.2972e-06, -9.0101e-08, 4.4007e-09, -1.4314e-10, 2.7806e-12, -2.4377e-14),
    12: (-0.99447, 3.0842e-02, -2.2883e-02, 9.6637e-03, -3.3611e-03, 8.6953e-04, -1.6116e-04, 2.1309e-05, -2.0235e-06, 1.3871e-07, -6.8321e-09, 2.3679e-10, -5.5e-12, 7.7044e-14, -4.9281e-16),
    13: (-4.4958, 4.6037e-02, -7.0252e-03, -2.1886e-03, 1.1686e-03, -2.647e-04, 3.7888e-05, -3.7841e-06, 2.7507e-07, -1.4789e-08, 5.8548e-10, -1.6627e-11, 3.2028e-13, -3.7386e-15, 1.9902e-17),
    14: (-1.2342, -4.896e-02, 7.7141e-03, -1.1389e-03, 1.4717e-04, -1.2012e-05, 4.6461e-07, 7.5632e-09, -1.916e-09, 1.1039e-10, -3.6033e-12, 7.3591e-14, -9.283e-16, 6.5708e-18, -1.9643e-20),
    15: (-0.99858, -6.4095e-02, 1.4618e-02, -2.9548e-03, 4.6757e-04, -5.5095e-05, 4.7645e-06, -3.0153e-07, 1.3944e-08, -4.6848e-10, 1.1276e-11, -1.8904e-13, 2.0927e-15, -1.3728e-17, 4.0358e-20),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
