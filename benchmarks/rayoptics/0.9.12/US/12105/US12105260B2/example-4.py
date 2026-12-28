"""US12105260B2/example-4: miniature camera lens, 7 elements, 4.79 mm, f/1.95. RayOptics 0.9.12.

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
EPD = 4.79 / 1.95
HALF_FIELD = 44.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.4607, None),  # 1: stop
    (1.8826, 0.5274, (1.55, 56.11)),
    (3.6039, 0.3248, None),
    (3.7908, 0.24, (1.67, 20.37)),
    (3.7301, 0.1498, None),  # 5
    (-242.314, 0.4, (1.55, 56.11)),
    (-4.8743, 0.3573, None),
    (-2.9022, 0.4024, (1.68, 19.25)),
    (-5.5771, 0.25, None),
    (-10.5605, 0.45, (1.61, 28.31)),  # 10
    (-4.1108, 0.1, None),
    (3.3949, 0.5, (1.67, 20.37)),
    (4.3446, 0.9452, None),
    (-4.2009, 0.3798, (1.62, 25.92)),
    (7.023, 0.1835, None),  # 15
    (0.0, 0.21, (1.52, 64.2)),
    (0.0, 0.41, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.2736, -6.997e-03, 1.6579e-02, -6.494e-02, 1.4062e-01, -1.7804e-01, 1.3455e-01, -5.8346e-02, 1.2969e-02, -1.0303e-03),
    3: (0.596, -1.7547e-02, -3.4413e-02, 1.5492e-01, -3.9478e-01, 5.9935e-01, -5.3807e-01, 2.735e-01, -6.8621e-02, 5.5634e-03),
    4: (-0.2282, -9.4312e-02, 1.2733e-02, -1.9705e-01, 5.7364e-01, -9.5188e-01, 1.0487e+00, -7.3271e-01, 2.8969e-01, -4.9588e-02),
    5: (2.6372, -6.2496e-02, -6.3174e-02, 1.7799e-01, -5.3108e-01, 1.0756e+00, -1.2625e+00, 8.5875e-01, -3.16e-01, 4.8168e-02),
    6: (-80.0, 2.1209e-02, -2.085e-03, 3.5558e-02, -1.5703e-01, 3.3935e-01, -3.971e-01, 2.5689e-01, -8.1887e-02, 9.3602e-03),
    7: (-18.1378, -3.1371e-02, 3.7085e-02, -1.1401e-01, 3.8417e-01, -7.9824e-01, 9.9474e-01, -7.371e-01, 2.9928e-01, -5.0229e-02),
    8: (1.1557, -7.3168e-02, 5.1194e-02, -1.5707e-01, 4.9876e-01, -9.0352e-01, 9.6753e-01, -6.2035e-01, 2.2147e-01, -3.3775e-02),
    9: (7.4849, -6.2021e-02, -5.2886e-02, 1.7572e-01, -2.5602e-01, 2.5203e-01, -1.6641e-01, 6.9237e-02, -1.6047e-02, 1.5541e-03),
    10: (34.2638, 3.5044e-02, -1.0639e-01, 1.4899e-01, -1.5138e-01, 1.0657e-01, -5.1495e-02, 1.605e-02, -2.8786e-03, 2.2578e-04),
    11: (-2.3621, 2.0766e-02, -2.6001e-02, 2.6488e-02, -1.9597e-02, 8.7226e-03, -2.6016e-03, 5.5214e-04, -7.7167e-05, 5.1454e-06),
    12: (0.6395, -3.2012e-02, -1.6769e-02, 1.0716e-02, -3.0231e-03, 3.8638e-05, 2.2875e-04, -6.5501e-05, 7.7546e-06, -3.481e-07),
    13: (-0.1282, 1.6675e-02, -4.3285e-02, 2.3297e-02, -7.8608e-03, 1.7429e-03, -2.48e-04, 2.167e-05, -1.0565e-06, 2.1981e-08),
    14: (-0.2133, 9.9941e-03, -2.3687e-02, 8.806e-03, -1.2839e-03, 5.7151e-05, 6.955e-06, -1.1274e-06, 6.2123e-08, -1.2696e-09),
    15: (-16.7852, -1.1094e-02, -1.0016e-02, 4.342e-03, -1.0323e-03, 1.7831e-04, -2.1665e-05, 1.6671e-06, -7.1321e-08, 1.2815e-09),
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
