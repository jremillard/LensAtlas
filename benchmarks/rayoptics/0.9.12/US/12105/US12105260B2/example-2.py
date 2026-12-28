"""US12105260B2/example-2: miniature camera lens, 7 elements, 4.74 mm, f/1.92. RayOptics 0.9.12.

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
EPD = 4.74 / 1.92
HALF_FIELD = 43.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.4536, None),  # 1: stop
    (1.9355, 0.5135, (1.55, 56.11)),
    (3.669, 0.3623, None),
    (4.5593, 0.24, (1.67, 20.37)),
    (4.5096, 0.1235, None),  # 5
    (-24.3762, 0.3998, (1.55, 56.11)),
    (-4.4472, 0.4112, None),
    (-3.4134, 0.3925, (1.68, 19.25)),
    (-9.273, 0.3003, None),
    (674.6646, 0.45, (1.61, 28.31)),  # 10
    (-3.6488, 0.1, None),
    (3.6577, 0.4941, (1.67, 20.37)),
    (3.4162, 0.957, None),
    (-5.2214, 0.3798, (1.62, 25.92)),
    (5.759, 0.1966, None),  # 15
    (0.0, 0.21, (1.52, 64.2)),
    (0.0, 0.37, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.2976, -6.922e-03, 1.8797e-02, -6.5978e-02, 1.2521e-01, -1.2946e-01, 6.8384e-02, -1.0601e-02, -4.8453e-03, 1.6891e-03),
    3: (1.038, -1.353e-02, -3.5778e-02, 1.4301e-01, -3.2839e-01, 4.4203e-01, -3.3504e-01, 1.2574e-01, -1.1743e-02, -3.3928e-03),
    4: (-0.4275, -9.3508e-02, 9.9802e-03, -1.8535e-01, 5.1592e-01, -8.0703e-01, 8.494e-01, -5.7519e-01, 2.2236e-01, -3.7429e-02),
    5: (3.4679, -5.5452e-02, -5.9281e-02, 1.5631e-01, -4.6261e-01, 9.1891e-01, -1.0465e+00, 6.8766e-01, -2.437e-01, 3.5704e-02),
    6: (-91.4829, 3.3688e-02, 3.405e-03, 2.258e-02, -1.5021e-01, 3.3237e-01, -3.8953e-01, 2.5344e-01, -8.2929e-02, 1.0253e-02),
    7: (-22.5749, -2.9809e-02, 2.3245e-02, -1.5962e-02, 8.5374e-02, -2.6692e-01, 4.0686e-01, -3.3914e-01, 1.4833e-01, -2.6029e-02),
    8: (1.8071, -6.975e-02, 3.8655e-02, -1.1014e-01, 3.2148e-01, -5.4601e-01, 5.4663e-01, -3.2562e-01, 1.075e-01, -1.5093e-02),
    9: (16.5103, -6.9448e-02, -3.54e-02, 1.2423e-01, -1.7851e-01, 1.6399e-01, -9.7235e-02, 3.5772e-02, -7.3165e-03, 6.2683e-04),
    10: (72.0476, 2.6563e-02, -4.4213e-02, 5.8923e-02, -5.6057e-02, 3.2982e-02, -1.2338e-02, 2.8438e-03, -3.6905e-04, 2.0786e-05),
    11: (-10.6597, 2.6215e-02, -4.7472e-03, 1.4304e-02, -1.7224e-02, 9.3204e-03, -2.9198e-03, 5.4765e-04, -5.7156e-05, 2.5568e-06),
    12: (0.445, -1.6852e-02, -1.9786e-02, 1.0506e-02, -2.9203e-03, 4.641e-04, -3.2704e-05, -1.2425e-06, 3.5792e-07, -1.6908e-08),
    13: (-1.2963, 1.174e-03, -3.069e-02, 1.6154e-02, -4.9877e-03, 1.0018e-03, -1.2884e-04, 1.0144e-05, -4.441e-07, 8.2747e-09),
    14: (0.1243, 6.6498e-03, -2.45e-02, 9.6657e-03, -1.4892e-03, 7.648e-05, 6.5346e-06, -1.1681e-06, 6.4066e-08, -1.274e-09),
    15: (-5.468, -1.4096e-02, -9.4011e-03, 3.7642e-03, -6.6662e-04, 7.6204e-05, -6.3863e-06, 3.8241e-07, -1.4015e-08, 2.2654e-10),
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
