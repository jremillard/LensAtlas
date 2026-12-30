"""Miniature camera lens, 7 elements, 3.66 mm, f/1.799. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 2.04269

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.82564, 0.023727, -0.041634, 0.074964, -0.097621, 0.062981, -0.012243, -0.0058284),
    3: (43.758, -0.23762, 0.86267, -2.0073, 3.0021, -2.7846, 1.4384, -0.31843),
    4: (-1.4334, -0.26042, 0.67235, -1.3192, 1.9357, -1.8464, 0.98423, -0.22385),
    5: (-0.19295, -0.1811, 0.17694, -0.033004, -0.19672, 0.38248, -0.35077, 0.12369),
    6: (131.4, -0.05831, 0.21426, -0.97899, 2.2591, -3.0411, 2.2281, -0.69559),
    7: (35.111, -1.2903, 6.9505, -20.892, 34.571, -32.029, 15.576, -3.1012),
    8: (27.097, -1.1679, 5.7705, -17.386, 28.791, -26.447, 12.616, -2.435),
    9: (70.176, 0.093695, -0.75355, 0.94546, -0.5303, 0.087611, 0.026628, -0.0078991),
    10: (27.106, 0.33319, -0.76245, 0.80822, -0.4896, 0.16561, -0.027437, 0.0014993),
    12: (-2.3192, -0.093375, -0.11702, 0.11582, -0.0077978, -0.03882, 0.018201, -0.0026177),
    13: (-89.361, 0.13331, -0.34814, 0.29388, -0.12525, 0.024292, -0.0010155, -0.0001615),
    14: (14.452, -0.29043, 0.080955, 0.025085, -0.017309, 0.0035765, -0.00027153, 2.0801e-06),
    15: (-7.408, -0.21381, 0.11645, -0.03988, 0.0085547, -0.0011079, 7.5354e-05, -2.031e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.862, 0.3, 1.544),  # 1
    (0.0, 0.199, 1.544),  # 2: stop
    (14.476, 0.045, None),
    (1.682, 0.209, 1.91),
    (1.297, 0.434, None),  # 5
    (104.874, 0.592, 1.544),
    (-6.657, 0.006, None),
    (-9.354, 0.23, 1.64),
    (-11.849, 0.125, None),
    (-104.942, 0.2, 1.64),  # 10
    (-601.005, 0.268, None),
    (1.91, 0.413, 1.544),
    (7.806, 0.62, None),
    (-7.636587, 0.25, 1.535),
    (1.863599, 0.175, None),  # 15
    (0.0, 0.21, 1.516),
    (0.0, 0.321, None),  # 17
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
lens = build(ROWS, angle=37.965)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
