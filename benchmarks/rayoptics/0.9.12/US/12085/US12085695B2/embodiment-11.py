"""US12085695B2/embodiment-11: miniature camera lens, 10 elements, 8.67 mm, f/1.95. RayOptics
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
EPD = 8.67 / 1.95
HALF_FIELD = 42.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.829, None),  # 1: stop
    (3.1846, 0.926, (1.545, 56.1)),
    (4.2838, 0.061, None),
    (4.1927, 0.423, (1.544, 56)),
    (8.0357, 0.289, None),  # 5
    (13.2839, 0.32, (1.686, 18.4)),
    (8.6562, 0.28, None),
    (82.7864, 0.756, (1.544, 56)),
    (-8.8742, 0.134, None),
    (-6.8466, 0.37, (1.686, 18.4)),  # 10
    (-9.5641, 0.118, None),
    (-17.5788, 0.38, (1.686, 18.4)),
    (-29.3127, -0.193, None),
    (0.0, 0.93, None),
    (15.3941, 0.432, (1.686, 18.4)),  # 15
    (16.2539, 0.517, None),
    (5.3032, 0.52, (1.534, 56)),
    (4.1672, 0.25, None),
    (3.9656, 0.642, (1.587, 28.3)),
    (5.3796, 1.062, None),  # 20
    (-14.3078, 0.7, (1.587, 28.3)),
    (7.3296, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.2535, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (-0.682597, 2.035108e-03, 1.161278e-03, -6.821669e-04, 2.849877e-04, -7.031533e-05, 9.426352e-06, -6.31185e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-23.1581, 1.344161e-02, -4.958853e-03, -1.105542e-04, -1.776127e-04, 2.018908e-04, -4.486849e-05, 3.043972e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-27.5952, 1.940684e-02, -1.119129e-02, 4.888725e-03, -2.470882e-03, 8.261662e-04, -1.2991e-04, 7.54722e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-2.17162, -1.032233e-02, 8.796202e-03, -5.187272e-03, 2.659251e-03, -9.368838e-04, 1.946845e-04, -1.663539e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (14.8253, -2.101531e-02, 6.092744e-03, -3.334195e-04, -7.035175e-04, 2.593609e-04, -2.441415e-05, -3.152199e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-9.17242, -1.446275e-02, 4.054376e-03, 1.249643e-04, -8.360434e-04, 2.65601e-04, -1.515087e-05, -1.78237e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-99.0, -2.648526e-03, -6.335425e-03, 6.970709e-03, -5.364833e-03, 2.36513e-03, -6.37189e-04, 1.017406e-04, -7.342312e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (10.1079, 2.045991e-02, -5.192459e-02, 5.315717e-02, -3.245859e-02, 1.252032e-02, -3.143139e-03, 5.07823e-04, -4.873829e-05, 2.116963e-06, 0.0, 0.0, 0.0, 0.0),
    10: (5.46366, 3.746322e-02, -8.251297e-02, 7.856931e-02, -3.852235e-02, 6.682927e-03, 2.995508e-03, -2.265913e-03, 6.617586e-04, -9.387847e-05, 1.854252e-06, 1.504226e-06, -2.235006e-07, 1.090519e-08),
    11: (0.0, 4.18806e-02, -8.818966e-02, 8.808752e-02, -5.286796e-02, 2.069012e-02, -5.605045e-03, 1.102922e-03, -1.645752e-04, 1.875652e-05, -1.470222e-06, 5.675544e-08, 0.0, 0.0),
    12: (42.9778, 9.536198e-03, -3.539476e-02, 3.479961e-02, -1.935631e-02, 6.593519e-03, -1.437522e-03, 2.001642e-04, -1.632124e-05, 5.870299e-07, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -1.722996e-02, 8.560569e-03, -5.385857e-03, 2.381922e-03, -7.798733e-04, 1.748443e-04, -2.397537e-05, 1.790758e-06, -5.579744e-08, 0.0, 0.0, 0.0, 0.0),
    15: (4.27241, -2.549747e-02, 1.302099e-02, -4.413782e-03, 2.828587e-04, 2.772114e-04, -1.126487e-04, 2.103873e-05, -2.174591e-06, 1.200576e-07, -2.765676e-09, 0.0, 0.0, 0.0),
    16: (13.3037, -3.073863e-02, 1.547966e-02, -5.67588e-03, 1.126047e-03, -9.625027e-05, -8.186592e-06, 3.054551e-06, -3.268746e-07, 1.613364e-08, -3.11154e-10, 0.0, 0.0, 0.0),
    17: (-3.66108, -1.014198e-02, 2.048797e-03, -1.342388e-03, 2.815837e-04, -1.871265e-05, -2.775334e-06, 7.531424e-07, -7.936514e-08, 4.59246e-09, -1.424677e-10, 1.845722e-12, 0.0, 0.0),
    18: (-4.52099, -5.091688e-03, 2.232707e-03, -1.717594e-03, 5.379376e-04, -1.011931e-04, 1.256943e-05, -1.052042e-06, 5.852913e-08, -2.06922e-09, 4.199128e-11, -3.718565e-13, 0.0, 0.0),
    19: (-1.56382, -2.756413e-02, 2.729461e-03, 5.41233e-05, -4.719459e-05, 3.160312e-06, 2.418275e-07, -4.961604e-08, 3.460086e-09, -1.329259e-10, 2.98929e-12, -3.703541e-14, 1.959926e-16, 0.0),
    20: (-1.04886, -2.212417e-02, 6.706214e-04, 4.465652e-04, -7.917989e-05, 4.393398e-06, 2.156994e-07, -4.989447e-08, 3.663997e-09, -1.539733e-10, 4.026869e-12, -6.466185e-14, 5.81448e-16, -2.224143e-18),
    21: (0.651459, -2.950374e-02, 5.561737e-03, -6.170202e-04, 4.627985e-05, -1.848719e-06, -4.036205e-08, 1.119916e-08, -7.913711e-10, 3.227992e-11, -8.319805e-13, 1.338022e-14, -1.228622e-16, 4.925675e-19),
    22: (-0.823531, -3.110127e-02, 5.830824e-03, -7.080242e-04, 4.702206e-05, -4.861413e-07, -2.118815e-07, 2.173423e-08, -1.159003e-09, 3.8986e-11, -8.53908e-13, 1.184549e-14, -9.468081e-17, 3.325012e-19),
}  # fmt: skip

ELEMENTS = {
    1: 2,
    2: 4,
    3: 6,
    4: 8,
    5: 10,
    6: 12,
    7: 15,
    8: 17,
    9: 19,
    10: 21,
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
