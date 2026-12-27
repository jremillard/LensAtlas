"""US11953656B2/embodiment-2: miniature camera lens, 9 elements, 4.352 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 4.352 / 1.9
HALF_FIELD = 35.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.341, None),  # 1: stop
    (1.959, 0.269, (1.544, 55.9)),
    (2.284, 0.135, None),
    (3.366, 0.196, (1.639, 23.5)),
    (2.029, 0.039, None),  # 5
    (1.941, 0.81, (1.544, 55.9)),
    (23.371, 0.054, None),
    (9.394, 0.321, (1.544, 55.9)),
    (-142.714, 0.78, None),
    (-57.674, 0.545, (1.544, 55.9)),  # 10
    (-4.342, 0.05, None),
    (-4.377, 0.427, (1.639, 23.5)),
    (-10.187, 0.053, None),
    (12.408, 0.358, (1.544, 55.9)),
    (-15.476, 0.116, None),  # 15
    (-13.872, 0.27, (1.544, 55.9)),
    (-4.795, 0.274, None),
    (-36.293, 0.197, (1.535, 55.7)),
    (1.43, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),  # 20
    (0.0, 0.258, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.67198, -8.098e-04, -9.855e-03, 2.6e-02, -7.6273e-02, 1.7659e-01, -2.5075e-01, 2.0517e-01, -8.8945e-02, 1.6051e-02),
    3: (-8.0865, 2.471e-02, -4.1118e-02, 6.151e-02, -1.7423e-01, 3.5861e-01, -4.606e-01, 3.618e-01, -1.5487e-01, 2.7857e-02),
    4: (-23.508, -3.2489e-02, 9.157e-02, -4.3399e-01, 1.179e+00, -1.8897e+00, 1.8489e+00, -1.0764e+00, 3.4162e-01, -4.5421e-02),
    5: (-13.47, 5.1081e-02, -5.2705e-02, -1.1508e-01, 6.5844e-01, -1.2805e+00, 1.3822e+00, -8.6624e-01, 2.9348e-01, -4.1592e-02),
    6: (-6.1958, 7.4561e-03, 1.9537e-02, -7.5405e-02, 7.3006e-02, 3.9726e-02, -1.7052e-01, 1.668e-01, -7.1848e-02, 1.1936e-02),
    7: (-2683.8, -1.4048e-01, 1.3677e-01, -4.1353e-01, 9.2e-01, -1.2575e+00, 1.067e+00, -5.451e-01, 1.5412e-01, -1.8504e-02),
    8: (-202.66, -1.7388e-01, 1.3457e-01, -3.5087e-01, 7.8436e-01, -1.0128e+00, 7.9886e-01, -3.7641e-01, 9.7393e-02, -1.067e-02),
    9: (-1539200.0, -7.6435e-02, 2.0369e-02, -8.0247e-03, -2.9779e-02, 1.0673e-01, -1.3927e-01, 9.0631e-02, -2.979e-02, 3.9915e-03),
    10: (-12305.0, -2.4174e-02, -1.0532e-02, -9.4324e-02, 2.1433e-01, -2.935e-01, 2.484e-01, -1.3184e-01, 4.0283e-02, -5.244e-03),
    11: (-47.568, -5.5776e-02, 3.1923e-04, -1.3866e-01, 2.35e-01, -1.817e-01, 7.45e-02, -1.6797e-02, 2.0925e-03, -1.1616e-04),
    12: (5.9875, -6.3919e-02, 9.0438e-02, -2.358e-01, 3.1829e-01, -2.3139e-01, 9.7581e-02, -2.4528e-02, 3.5135e-03, -2.4619e-04),
    13: (9.3047, -9.15e-02, 9.2186e-02, -1.0921e-01, 7.539e-02, -2.6536e-02, 4.4152e-03, -3.0239e-04, 2.1887e-05, -2.948e-06),
    14: (43.412, 5.096e-02, -1.0753e-01, 5.5103e-02, -5.061e-02, 4.5146e-02, -2.247e-02, 6.1564e-03, -8.9675e-04, 5.5109e-05),
    15: (-58.401, 1.8159e-01, -1.9307e-01, 9.0294e-02, -2.4366e-02, 4.0726e-03, -4.3582e-04, 3.123e-05, -1.6327e-06, 4.6693e-08),
    16: (27.409, 1.7776e-01, -1.9331e-01, 9.0331e-02, -2.4365e-02, 4.0746e-03, -4.3509e-04, 3.1352e-05, -1.6213e-06, 4.8893e-08),
    17: (-80.574, 1.8866e-01, -1.932e-01, 9.0288e-02, -2.4371e-02, 4.0714e-03, -4.3573e-04, 3.1291e-05, -1.6189e-06, 5.1167e-08),
    18: (115.45, -1.0351e-01, 2.3018e-02, 1.0803e-02, -7.2836e-03, 2.0614e-03, -3.6217e-04, 4.1372e-05, -2.8129e-06, 8.524e-08),
    19: (-7.5362, -8.9811e-02, 4.1097e-02, -1.1429e-02, 2.18e-03, -3.2776e-04, 4.1262e-05, -3.9078e-06, 2.2753e-07, -5.8609e-09),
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
