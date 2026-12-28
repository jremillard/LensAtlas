"""US11391928B2/embodiment-7: telephoto lens, 6 elements, 32.32 mm, f/3.5. RayOptics 0.9.12.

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
EPD = 32.32 / 3.5
HALF_FIELD = 11.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.054, None),  # 1: stop
    (9.137, 1.766, (1.544, 56)),
    (146.277, 0.503, None),
    (19.761, 0.893, (1.71, 15)),
    (10.835, 0.264, None),  # 5
    (27.139, 1.06, (1.544, 56)),
    (41.741, 0.08, None),
    (15.274, 0.517, (1.544, 56)),
    (11.997, 2.222, None),
    (25.744, 1.571, (1.686, 18.4)),  # 10
    (88.735, 0.635, None),
    (6.464, 1.228, (1.535, 56.3)),
    (4.427, 14.28, None),
    (0.0, 0.537, (1.517, 64.2)),
    (0.0, 3.528, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.01902, 8.2798e-05, -1.3106e-05, 7.9674e-07, -3.1972e-08, 5.7254e-10, -2.4087e-11, 0.0),
    3: (50.0, 1.5936e-04, 2.46e-05, -4.4893e-07, -6.4245e-08, 2.9389e-09, -5.6092e-11, 0.0),
    4: (-1.5077, -2.523e-03, 2.9522e-04, -2.2267e-05, 9.7434e-07, -2.0713e-08, 1.5926e-10, 0.0),
    5: (1.1611, -4.0904e-03, 6.1389e-04, -5.9837e-05, 3.245e-06, -8.7509e-08, 9.2048e-10, 0.0),
    6: (25.395, -3.3677e-04, 2.8925e-04, -3.2547e-05, 1.6962e-06, -3.496e-08, -1.9281e-10, 9.0098e-12),
    7: (23.523, -2.9595e-04, -8.4061e-06, 8.0981e-07, -1.1002e-08, -2.4002e-09, 2.0646e-11, 0.0),
    8: (-44.973, 1.606e-04, 3.7495e-07, -8.9053e-07, 2.3313e-08, 2.7492e-09, -6.5191e-11, 0.0),
    9: (-8.6355, 5.7985e-04, 1.4755e-05, -4.6586e-06, 7.1212e-07, -5.8933e-08, 2.6194e-09, -4.6617e-11),
    10: (4.6879, 1.6379e-03, -1.8998e-04, 2.1296e-05, -1.5239e-06, 6.8137e-08, -1.5235e-09, 1.0968e-11),
    11: (50.0, 1.8616e-03, -2.7202e-04, 3.6028e-05, -3.0811e-06, 1.6521e-07, -4.5178e-09, 4.3543e-11),
    12: (-5.1148, -2.3148e-03, -1.7706e-04, 2.7067e-05, -2.5341e-06, 1.5255e-07, -5.1054e-09, 6.6018e-11),
    13: (-3.036, -2.2509e-03, 2.1003e-05, 5.9971e-07, 1.4607e-07, -1.5228e-08, 5.1521e-10, -6.2414e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
