"""US11747595B2/embodiment-2: miniature camera lens, 7 elements, 5.524 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 5.524 / 1.6
HALF_FIELD = 39.285

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.638, None),  # 1: stop
    (2.689, 0.896, (1.5444, 55.82)),
    (9.923, 0.132, None),
    (4.07, 0.25, (1.67, 19.39)),
    (3.141, 0.688, None),  # 5
    (55.326, 0.32, (1.67, 19.39)),
    (7.741, 0.065, None),
    (11.534, 0.897, (1.5444, 55.82)),
    (-12.1, 0.324, None),
    (10.972, 0.464, (1.5922, 30.82)),  # 10
    (8.986, 0.214, None),
    (1.829, 0.46, (1.5444, 55.82)),
    (3.477, 1.027, None),
    (41.074, 0.452, (1.5661, 37.71)),
    (2.434, 0.361, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.392, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.076964, -1.1038e-04, 3.0216e-03, -4.832e-03, 5.1488e-03, -3.3944e-03, 1.4e-03, -3.5072e-04, 4.8342e-05, -2.8346e-06),
    3: (-20.309, -2.9014e-02, 2.7777e-02, -1.7762e-02, 8.4507e-03, -3.1847e-03, 9.8271e-04, -2.44e-04, 4.1295e-05, -3.255e-06),
    4: (-16.042, -3.8205e-02, 2.4921e-02, -1.1097e-03, -1.1809e-02, 1.1448e-02, -5.7904e-03, 1.7438e-03, -2.9233e-04, 2.1466e-05),
    5: (-5.0559, -2.4475e-02, 1.304e-02, 1.329e-02, -2.8404e-02, 2.6679e-02, -1.5522e-02, 5.6954e-03, -1.2075e-03, 1.1386e-04),
    6: (-23.581, -4.9376e-02, 9.6657e-03, -1.627e-02, 1.6307e-02, -1.3386e-02, 7.3053e-03, -2.5138e-03, 4.7051e-04, -3.315e-05),
    7: (-29.195, -3.2301e-02, -4.9627e-03, 2.9299e-03, -1.8067e-03, 1.9836e-03, -1.4367e-03, 5.1849e-04, -8.7974e-05, 5.7503e-06),
    8: (17.508, -1.921e-03, -1.305e-02, 4.8743e-03, 2.8341e-03, -2.8744e-03, 1.0195e-03, -1.8275e-04, 1.6534e-05, -5.9776e-07),
    9: (14.121, -1.2063e-02, 3.8563e-03, -1.1629e-02, 1.0203e-02, -5.1105e-03, 1.6992e-03, -3.6229e-04, 4.3819e-05, -2.2288e-06),
    10: (15.835, -2.3132e-02, 2.2478e-02, -1.7861e-02, 8.3297e-03, -2.7781e-03, 6.4972e-04, -9.7803e-05, 8.2854e-06, -2.9498e-07),
    11: (8.7743, -1.2025e-01, 7.9831e-02, -3.7231e-02, 1.2186e-02, -2.9156e-03, 4.9972e-04, -5.6435e-05, 3.6672e-06, -1.0263e-07),
    12: (-3.405, -1.0093e-02, 1.0552e-03, -7.8265e-03, 3.5189e-03, -7.9913e-04, 1.0834e-04, -8.6679e-06, 3.7351e-07, -6.651e-09),
    13: (-1.9658, 7.4157e-02, -5.6051e-02, 1.8038e-02, -3.6347e-03, 4.9354e-04, -4.5438e-05, 2.7284e-06, -9.6566e-08, 1.5282e-09),
    14: (7.2172, -1.0249e-01, 3.8074e-02, -7.6868e-03, 9.8979e-04, -8.4138e-05, 4.7171e-06, -1.6845e-07, 3.486e-09, -3.1937e-11),
    15: (-9.294, -5.2393e-02, 1.6023e-02, -3.1133e-03, 3.69e-04, -2.775e-05, 1.4131e-06, -5.0235e-08, 1.155e-09, -1.2637e-11),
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
