"""US12554099B2/embodiment-6: miniature camera lens, 11 elements, 7.39 mm, f/1.52. RayOptics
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
EPD = 7.39 / 1.52
HALF_FIELD = 39.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.87, None),  # 1: stop
    (3.542, 1.096, (1.545, 56.1)),
    (25.734, 0.09, None),
    (7.563, 0.366, (1.679, 18.4)),
    (5.016, 0.551, None),  # 5
    (13.239, 0.28, (1.701, 14.9)),
    (9.708, 0.161, None),
    (0.0, 0.046, None),
    (16.734, 0.498, (1.544, 56)),
    (-24.044, 0.064, None),  # 10
    (-12.545, 0.28, (1.587, 28.3)),
    (-165.123, 0.055, None),
    (-213.92, 0.4, (1.544, 56)),
    (138.503, 0.03, None),
    (163.824, 0.557, (1.544, 56)),  # 15
    (-36.543, 0.209, None),
    (20.036, 0.461, (1.587, 28.3)),
    (14.257, 0.144, None),
    (4.839, 0.584, (1.562, 44.6)),
    (7.041, 0.399, None),  # 20
    (3.0, 0.604, (1.544, 56)),
    (4.186, 1.0, None),
    (-11.553, 0.72, (1.534, 56)),
    (5.772, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),  # 25
    (0.0, 0.277, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    2: (-0.68678, 1.3706e-03, 6.1667e-04, -2.9067e-04, 7.8674e-05, -1.1306e-05, 6.5186e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-16.771, 1.4046e-02, -1.0795e-02, 4.2153e-03, -8.9032e-04, 9.8153e-05, -4.335e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.9535, 1.8113e-02, -1.5153e-02, 5.9618e-03, -1.2091e-03, 1.2604e-04, -5.0295e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-0.82295, 7.0665e-03, -7.9962e-03, 2.3879e-03, -2.6164e-04, -2.7851e-05, 5.5239e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-66.608, -5.4126e-03, -8.6571e-03, 2.6709e-03, -6.599e-05, -7.8429e-05, 9.2057e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (10.153, -4.1861e-03, -1.283e-02, 5.2465e-03, -6.0776e-04, -1.9483e-05, 9.3293e-06, -4.1751e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-99.0, 1.2401e-02, -1.1767e-02, 2.4979e-03, 4.5546e-04, -3.3296e-04, 6.1994e-05, -4.2406e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (60.0, 1.3146e-02, -6.4397e-03, -2.2577e-03, 1.9973e-03, -5.2276e-04, 6.4056e-05, -3.2409e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-48.089, 1.815e-03, 6.232e-03, -7.8593e-03, 3.4886e-03, -7.4973e-04, 7.9581e-05, -3.344e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -1.0558e-03, 5.3358e-03, -5.2109e-03, 1.9695e-03, -3.944e-04, 4.079e-05, -1.678e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -7.776e-04, -6.9374e-04, -2.7864e-03, 1.5785e-03, -3.9892e-04, 5.8245e-05, -4.6944e-06, 1.5839e-07, 0.0, 0.0, 0.0, 0.0),
    14: (-99.0, -3.2751e-04, -6.0799e-05, -8.3407e-06, -1.0695e-06, -1.3019e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (-99.0, -3.6875e-04, -4.5567e-05, -5.4669e-06, -7.0573e-07, -9.1981e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, -3.0997e-03, -1.1724e-03, -2.8102e-03, 1.6753e-03, -4.6243e-04, 7.8404e-05, -8.3255e-06, 5.0424e-07, -1.3151e-08, 0.0, 0.0, 0.0),
    17: (0.0, -3.836e-03, 7.6915e-04, -2.7792e-03, 1.0515e-03, -1.8409e-04, 1.5658e-05, -5.2989e-07, 2.2546e-09, 0.0, 0.0, 0.0, 0.0),
    18: (0.0, 5.0659e-03, -1.9473e-02, 9.9259e-03, -3.1304e-03, 6.5353e-04, -9.0256e-05, 7.7837e-06, -3.7005e-07, 7.2559e-09, 0.0, 0.0, 0.0),
    19: (-2.0591, 2.1259e-02, -2.0499e-02, 8.5015e-03, -2.4143e-03, 4.8407e-04, -6.8754e-05, 6.6946e-06, -4.2824e-07, 1.6498e-08, -2.9241e-10, 0.0, 0.0),
    20: (0.0, -7.121e-03, 4.5156e-03, -2.279e-03, 5.677e-04, -8.1525e-05, 6.3513e-06, -1.9951e-07, -4.2968e-09, 4.5949e-10, -8.7926e-12, 0.0, 0.0),
    21: (-1.0996, -2.7121e-02, -3.879e-03, 3.177e-03, -8.7808e-04, 1.221e-04, -8.6739e-06, 2.4533e-07, 4.4694e-09, -4.3813e-10, 7.5465e-12, 0.0, 0.0),
    22: (-1.1661, -2.2429e-04, -1.3579e-02, 6.277e-03, -1.6382e-03, 2.7369e-04, -3.0613e-05, 2.3179e-06, -1.1705e-07, 3.766e-09, -6.9647e-11, 5.6209e-13, 0.0),
    23: (-6.8176, -1.1977e-02, -3.7577e-03, 1.7207e-03, -2.5276e-04, 1.6026e-05, -6.4217e-08, -5.7756e-08, 4.0307e-09, -1.3202e-10, 2.2178e-12, -1.5419e-14, 0.0),
    24: (0.0, -1.4071e-02, -1.8603e-03, 1.1231e-03, -2.4832e-04, 3.3608e-05, -3.0687e-06, 1.9509e-07, -8.6567e-09, 2.6275e-10, -5.1922e-12, 6.0105e-14, -3.0884e-16),
}  # fmt: skip

ELEMENTS = {
    1: 2,
    2: 4,
    3: 6,
    4: 9,
    5: 11,
    6: 13,
    7: 15,
    8: 17,
    9: 19,
    10: 21,
    11: 23,
}  # number: front surface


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
