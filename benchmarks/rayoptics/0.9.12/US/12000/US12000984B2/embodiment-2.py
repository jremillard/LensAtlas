"""US12000984B2/embodiment-2: miniature camera lens, 8 elements, 8.963 mm, f/2. RayOptics 0.9.12.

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
EPD = 8.963 / 2
HALF_FIELD = 21.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.88, None),  # 1: stop
    (2.904, 1.088, (1.5444, 55.82)),
    (10.37, 0.118, None),
    (-49.934, 0.27, (1.64, 23.54)),
    (35.592, 0.07, None),  # 5
    (5.491, 0.75, (1.5444, 55.82)),
    (645.813, 0.076, None),
    (-65.189, 0.35, (1.661, 20.53)),
    (5.311, 0.598, None),
    (23.876, 0.519, (1.64, 23.54)),  # 10
    (-29.5, 0.942, None),
    (-9.891, 0.531, (1.661, 20.53)),
    (-7.499, 0.582, None),
    (-6.135, 0.5, (1.5444, 55.82)),
    (-6.471, 0.312, None),  # 15
    (-27.347, 0.6, (1.5444, 55.82)),
    (5.252, 0.771, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.839, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.43167, -3.8356e-05, -3.2498e-04, 3.0337e-04, -1.6835e-04, 4.1767e-05, -6.352e-06, 5.7987e-07, -1.5464e-08, -1.0464e-09),
    3: (-43.709, 8.5843e-03, -9.8477e-03, 6.072e-03, -1.9693e-03, 4.0385e-04, -5.2012e-05, 3.8434e-06, -1.3374e-07, 6.1451e-10),
    4: (-1000.0, 2.6575e-02, -1.7853e-02, 1.1739e-02, -4.2806e-03, 9.7226e-04, -1.3045e-04, 9.3967e-06, -3.272e-07, 2.2606e-09),
    5: (270.57, 4.8354e-03, 2.9635e-03, 8.3018e-04, -7.4656e-04, 2.2317e-04, -3.0624e-05, 2.2121e-06, -5.0541e-08, -2.5912e-08),
    6: (-18.805, -1.1313e-02, 1.5916e-02, -7.8277e-03, 2.6319e-03, -5.8915e-04, 8.3154e-05, -6.4102e-06, 1.283e-07, 8.4518e-09),
    7: (-1000.0, 1.1538e-02, -1.0865e-02, 4.1617e-03, -1.3663e-03, 3.2696e-04, -4.2575e-05, 1.7746e-06, -2.5744e-08, 3.6334e-08),
    8: (705.57, 7.5695e-03, -1.2675e-02, 9.1913e-03, -3.392e-03, 6.622e-04, -3.5665e-05, -1.1922e-05, 2.2469e-06, -7.5471e-08),
    9: (-12.059, 4.3687e-03, 4.1277e-04, 5.2809e-03, -2.2001e-03, 4.1683e-04, 7.6778e-05, -4.3567e-05, 4.0905e-06, 2.0648e-07),
    10: (94.47, -6.7616e-03, -1.7313e-03, 1.7666e-03, -1.0698e-03, 6.325e-04, -2.0022e-04, 3.4469e-05, -2.4137e-06, -2.6295e-08),
    11: (193.69, -5.2509e-03, -2.1686e-03, -7.4829e-04, 5.7735e-04, -2.0964e-04, 6.1125e-05, -1.062e-05, 6.1464e-07, 4.0868e-08),
    12: (24.647, -1.1076e-02, -2.4377e-03, -1.7005e-04, -1.5744e-03, 1.0781e-03, -3.2356e-04, 4.8491e-05, -1.4919e-06, -1.1866e-07),
    13: (6.4104, -1.3039e-02, 1.6812e-03, -1.29e-03, -3.2523e-04, 3.7004e-04, -9.8006e-05, 1.379e-05, -1.6699e-06, 1.7926e-07),
    14: (5.5573, 5.2103e-03, -7.0878e-03, 4.5655e-03, -2.6761e-03, 9.7153e-04, -1.872e-04, 1.7022e-05, -7.3351e-07, 4.4314e-08),
    15: (-72.174, 7.5068e-03, 3.6412e-03, -4.319e-03, 1.4916e-03, -2.6967e-04, 2.6316e-05, -1.27e-06, 3.1838e-08, -1.0621e-09),
    16: (91.471, -1.2958e-02, 4.519e-03, -1.6638e-03, 3.4704e-04, -4.6364e-05, 3.7936e-06, -1.143e-07, 2.7001e-09, -5.633e-10),
    17: (-34.602, -2.0366e-02, 3.4164e-03, -7.6296e-04, 1.1787e-04, -1.2363e-05, 7.5174e-07, -2.3552e-08, 1.4363e-09, -9.1184e-11),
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
