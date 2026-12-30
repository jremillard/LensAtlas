"""Wide-angle lens, 8 elements, 3.225 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.4083

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-6.3522, 0.04615, -0.012198, 0.0027802, -0.00048442, 6.0055e-05, -5.1432e-06, 2.8314e-07, -8.6985e-09, 1.1885e-10),
    3: (-0.56062, 0.058391, -0.0090126, -0.00086214, 0.0013157, -0.00036905, 2.9665e-05, 1.5567e-07, 3.6715e-08, 8.2876e-09),
    4: (-8.0782, 0.0038593, -0.0040448, -0.00084274, -0.00020313, 0.00032121, -5.0664e-05, 2.9316e-07, 2.9594e-07, 4.6464e-08),
    5: (-0.0072734, -0.00039581, -0.00090565, -0.00086067, -0.00017313, 2.0948e-05, 2.8467e-05, 1.1926e-05, 3.3503e-06, 7.8458e-07),
    6: (-2.5867, -0.0042515, -0.0010778, 0.00011159, -5.1422e-05, -5.8132e-05, -3.0504e-05, -9.7648e-06, -4.3155e-06, -4.9686e-06),
    7: (5.2424, -0.0016705, -0.0015913, 0.0014836, -0.00069072, 0.0011502, -0.00045504, -0.00013116, -4.9732e-05, 3.7482e-05),
    9: (7.0023, 0.0060446, -0.009458, 0.00048573, 0.00068203, -0.00088034, -0.0023674, -0.0027953, -0.0011301, 0.0034082),
    10: (5.4138, -0.050595, 0.052567, -0.073784, 0.075735, -0.059099, 0.026711, -0.0064455, 0.00063245, -0.00016264),
    11: (1407.5, -0.12886, 0.076944, -0.08081, 0.06209, -0.034368, 0.010844, -0.0021109, 0.00017495, 3.1914e-05),
    12: (-0.56014, -0.070292, 0.036548, -0.017971, 0.0067567, -0.001919, 0.0003638, -3.9592e-05, 1.8675e-06, -7.4266e-10),
    13: (7127.8, 0.0010555, -9.2075e-06, -1.8601e-05, -9.3365e-06, -1.7253e-06, -9.371e-08, 2.4944e-08, 1.2395e-08, 2.9124e-09),
    14: (-1473.3, -0.0018166, -0.00021906, -4.9239e-05, -1.6305e-06, 7.382e-07, 2.2762e-07, 3.9937e-08, 5.5795e-09, 2.1506e-10),
    15: (33.42, -0.010587, 0.00033402, 0.00063327, -0.00023107, -1.3901e-05, 1.8444e-05, -3.4339e-06, 2.1514e-07, -9.8398e-10),
    16: (-1.3388, 0.033186, -0.018141, 0.0060078, -0.0013953, 0.00023025, -2.4806e-05, 1.4843e-06, -3.8612e-08, -9.9278e-11),
    17: (-9.3147, -0.0010632, -0.0043038, 0.00095622, -9.2907e-05, 3.4961e-06, 7.1884e-08, -8.9357e-09, 1.8013e-10, -5.0302e-13),
    18: (-3.3287, -0.0075519, -0.00032272, 0.00017826, -2.1879e-05, 1.4181e-06, -5.3961e-08, 1.1285e-09, -1.0053e-11, -1.7644e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -2.651, None),  # 1
    (-16.078, 0.542, 1.5444),
    (8.795, 1.026, None),
    (20.565, 0.105, 1.5844),
    (4.709, 0.149, None),  # 5
    (3.709, 0.393, 1.67),
    (11.956, 0.436, None),
    (0.0, -0.037, None),  # 8: stop
    (7.051, 0.839, 1.5444),
    (-3.737, 0.248, None),  # 10
    (-48.808, 0.534, 1.67),
    (5.858, 0.467, None),
    (-195.438, 0.151, 1.6501),
    (33.322, 0.134, None),
    (19.3, 2.024, 1.5444),  # 15
    (-1.474, 0.265, None),
    (2.594, 0.775, 1.64),
    (1.127, 1.271, None),
    (0.0, 0.275, 1.5168),
    (0.0, 0.228, None),  # 20
]


def build(table, epd=EPD, angle=0.0, distance=1e10, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[14]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[16]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[17][0], 0.0, None)], first=17))
lens = build(ROWS, angle=50.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
