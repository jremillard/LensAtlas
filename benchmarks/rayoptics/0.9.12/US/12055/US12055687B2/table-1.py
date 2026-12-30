"""Camera lens, 9 elements, 13.01 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.19639

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-0.251, -0.0008003, -6.8573e-05, 7.0905e-06, -3.109e-06, 8.6377e-07, -1.2924e-07, 1.0106e-08, -3.0433e-10),
    2: (-98.6551, 0.0033265, -0.0030074, 0.0010177, -0.00018806, 2.0959e-05, -1.4465e-06, 6.0078e-08, -1.1957e-09),
    3: (98.4573, 0.0057642, -0.0041149, 0.001331, -0.00026262, 3.9949e-05, -4.7958e-06, 3.5609e-07, -1.1089e-08),
    4: (97.9819, 0.0010207, -0.00045407, -0.0002052, 0.00012529, -1.6498e-05, -6.8841e-07, 2.6795e-07, -1.3599e-08),
    5: (0.1924, -0.0016052, 0.0014077, -0.00066645, 4.6956e-05, 5.4308e-05, -1.8788e-05, 2.4275e-06, -1.1483e-07),
    6: (10.0831, 0.0003751, 0.00057016, -0.00094491, 0.00021098, 2.0749e-05, -1.7001e-05, 2.8553e-06, -1.6751e-07),
    8: (-59.2954, -0.0013374, 0.0026288, -0.0022143, 0.0010658, -0.00031177, 5.7054e-05, -6.0017e-06, 2.7214e-07),
    9: (-0.1086, -0.0043848, 0.0032113, -0.0017577, 0.00090221, -0.0002882, 5.5703e-05, -5.7313e-06, 2.1611e-07),
    10: (-12.5903, -0.0013747, 1.2861e-05, 0.00032853, -0.00023103, 8.8875e-05, -1.9144e-05, 2.1913e-06, -1.0067e-07),
    11: (96.4236, -0.0071409, 0.00015191, -0.00016619, 9.833e-05, -4.2315e-05, 1.0113e-05, -1.2471e-06, 6.4423e-08),
    12: (15.2053, -0.0095023, -0.0022262, 0.0013343, -0.00047075, 0.00010632, -1.6703e-05, 1.5987e-06, -6.0978e-08),
    13: (1.9185, -0.00041396, -0.0037627, 0.0017002, -0.0004094, 6.3704e-05, -6.5558e-06, 4.0528e-07, -1.0859e-08),
    14: (1.6734, 0.022319, -0.015022, 0.00428, -0.00080756, 0.00010574, -8.8951e-06, 4.0555e-07, -6.7499e-09),
    15: (47.0492, 0.0035335, -0.0037355, 0.00066171, -7.1122e-05, 4.4872e-06, -5.6345e-08, -1.0095e-08, 4.1044e-10),
    16: (-99.0, -0.030056, 0.011332, -0.0028152, 0.00045506, -4.8246e-05, 3.1988e-06, -1.1926e-07, 1.8952e-09),
    17: (18.5953, -0.0057739, 0.0024623, -0.00069649, 0.00012143, -1.3092e-05, 8.3779e-07, -2.8954e-08, 4.1456e-10),
    18: (-99.0, -0.0089831, 0.0019856, -0.00039095, 4.5253e-05, -3.1554e-06, 1.3665e-07, -3.4551e-09, 3.8877e-11),
    19: (-41.8901, -0.013461, 0.0023199, -0.00032437, 2.9008e-05, -1.7051e-06, 6.5735e-08, -1.5104e-09, 1.5414e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.978, 1.2984, 1.55),  # 1
    (89.5814, 0.0978, None),
    (32.5189, 0.3325, 1.65),
    (29.4201, 0.0789, None),
    (5.8123, 0.7583, 1.55),  # 5
    (18.0767, 0.1511, None),
    (0.0, 0.1397, None),
    (16.6745, 0.3845, 1.66),
    (3.5464, 1.1309, None),
    (14.4013, 1.3733, 1.65),  # 10
    (-27.3583, 1.0065, None),
    (-10.8626, 0.8606, 1.66),
    (-10.5837, 0.8167, None),
    (-5.6997, 0.326, 1.55),
    (-24.3474, 0.4162, None),  # 15
    (66.9336, 0.5, 1.55),
    (-18.4026, 0.2645, None),
    (42.4871, 0.6109, 1.55),
    (7.5755, 0.6959, None),
    (0.0, 0.3812, 1.52),  # 20
    (0.0, 1.39, None),  # 21
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
lens = build(ROWS, angle=23.75)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
