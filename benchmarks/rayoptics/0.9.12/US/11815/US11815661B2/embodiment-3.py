"""US11815661B2/embodiment-3: miniature camera lens, 9 elements, 6.7 mm, f/1.86. RayOptics 0.9.12.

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
EPD = 6.7 / 1.86
HALF_FIELD = 41.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.782, None),  # 1: stop
    (2.505, 0.94, (1.545, 56.1)),
    (15.827, 0.045, None),
    (11.627, 0.256, (1.66, 20.3)),
    (5.012, 0.475, None),  # 5
    (15.944, 0.255, (1.686, 18.4)),
    (14.181, 0.056, None),
    (0.0, 0.076, None),
    (190.508, 0.469, (1.544, 56)),
    (136.055, 0.205, None),  # 10
    (79.351, 0.443, (1.544, 56)),
    (-7.966, 0.072, None),
    (-8.483, 0.36, (1.566, 37.4)),
    (-47.619, 0.565, None),
    (9.851, 0.4, (1.584, 28.2)),  # 15
    (5.41, 0.168, None),
    (2.96, 0.666, (1.544, 56)),
    (10.264, 0.868, None),
    (-6.834, 0.564, (1.534, 55.9)),
    (4.81, 0.5, None),  # 20
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.293, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.42652, 3.5954e-03, 3.3715e-03, -2.836e-03, 2.1944e-03, -9.9118e-04, 2.5106e-04, -2.7517e-05, 0.0, 0.0),
    3: (-37.783, -1.884e-02, 3.6382e-02, -3.0506e-02, 1.5002e-02, -4.2846e-03, 6.4591e-04, -3.9796e-05, 0.0, 0.0),
    4: (2.0651, -2.76e-02, 4.4558e-02, -3.4428e-02, 1.592e-02, -3.8869e-03, 3.9928e-04, 0.0, 0.0, 0.0),
    5: (5.915, -1.9468e-02, 2.19e-02, -1.8528e-02, 1.0295e-02, -2.9014e-03, 3.5459e-04, 0.0, 0.0, 0.0),
    6: (-0.42902, -2.8345e-02, -2.3251e-03, 7.4548e-04, 2.613e-03, -8.2567e-04, 1.3243e-05, 0.0, 0.0, 0.0),
    7: (25.38, -2.0404e-02, -5.3878e-03, -3.3969e-03, 7.3879e-03, -2.5657e-03, 2.8838e-04, 0.0, 0.0, 0.0),
    9: (-1.0, 7.4571e-03, -2.7762e-02, 3.6876e-02, -4.4744e-02, 3.3516e-02, -1.429e-02, 3.2609e-03, -3.0687e-04, 0.0),
    10: (2.0, 5.5392e-03, -3.9945e-02, 4.4112e-02, -3.2315e-02, 1.4562e-02, -4.0301e-03, 6.6213e-04, -4.9034e-05, 0.0),
    11: (-26.553, 6.7002e-03, -2.3955e-02, -2.3211e-02, 4.9588e-02, -3.8128e-02, 1.606e-02, -3.8472e-03, 4.9284e-04, -2.6399e-05),
    12: (4.8553, 7.4261e-02, -9.4702e-02, 4.5667e-02, -1.0814e-02, 1.1922e-03, -1.5304e-05, -8.1689e-06, 4.9279e-07, 0.0),
    13: (4.8943, 3.0213e-02, -5.9094e-02, 3.769e-02, -1.3095e-02, 2.9387e-03, -4.4396e-04, 4.1063e-05, -1.7029e-06, 0.0),
    14: (-1.0, -3.3455e-02, -5.8576e-03, 1.4431e-02, -8.5563e-03, 2.6362e-03, -4.5108e-04, 4.2646e-05, -2.0497e-06, 3.7782e-08),
    15: (-5.3509, 7.8825e-03, -2.1405e-02, 1.0519e-02, -3.1673e-03, 4.9924e-04, -3.8047e-05, 1.1541e-06, -3.5255e-09, 0.0),
    16: (-25.243, -3.9182e-03, -1.2898e-02, 6.7044e-03, -1.8198e-03, 2.5656e-04, -1.5585e-05, -1.2069e-07, 5.6926e-08, -1.8454e-09),
    17: (-1.184, -3.8527e-02, 3.6106e-03, -2.9062e-03, 1.4025e-03, -3.1865e-04, 3.8892e-05, -2.6327e-06, 9.3427e-08, -1.36e-09),
    18: (8.1742, 9.5136e-03, -1.0118e-02, 1.7199e-03, 3.177e-05, -5.0357e-05, 7.4143e-06, -5.1184e-07, 1.7714e-08, -2.483e-10),
    19: (-0.000000000000000000030493, -4.2971e-02, 1.1872e-02, -2.0216e-03, 2.3913e-04, -1.8523e-05, 9.0625e-07, -2.6788e-08, 4.3254e-10, -2.8824e-12),
    20: (-1.0646, -4.8615e-02, 1.1124e-02, -1.6941e-03, 1.5617e-04, -8.1537e-06, 1.8932e-07, 1.4428e-09, -1.5984e-10, 2.2424e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17, 9: 19}  # number: front surface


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
