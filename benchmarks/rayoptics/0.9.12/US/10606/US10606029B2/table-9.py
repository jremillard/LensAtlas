"""Miniature camera lens, 6 elements, 4.388 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 1.9954

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.55091, 0.0014128, -0.0012808, -0.03952, -0.0094477, 0.008806, 0.030572, -0.030058),
    3: (4.822, -0.13504, 0.10547, -0.038218, -0.038247, 0.0098377, 0.0081251, -0.0095081),
    4: (13.181, -0.14797, 0.18908, -0.05373, -0.02835, 0.0040952, 0.010606, -0.014456),
    5: (5.3615, -0.047204, 0.085902, -0.037929, 0.013997, -0.026316, 0.04113, -0.037651),
    6: (0.0, -0.063052, -0.018688, -0.020392, -0.023712, 0.027733, -0.018508, 0.012039),
    7: (7.2624, -0.079629, -0.038335, 0.0092043, 0.0040173, -0.015151, 0.0081609, -0.0017263),
    8: (-59.338, -0.13114, 0.078421, -0.010999, -0.0011186, 0.0017105, -0.001381, 0.00027501),
    9: (-66.635, -0.10658, 0.05637, -0.0042838, -0.002219, -1.8909e-05, 0.00019514, -3.0667e-05),
    10: (-1.1002, -0.059437, -0.00084025, -0.00086528, -0.0012355, 0.00064394, -0.00016901, 1.6702e-06),
    11: (0.0, 0.024103, -0.03097, 0.0089287, -0.0015919, 0.00017115, -1.5764e-05, 1.1614e-06),
    12: (-1.2639, 0.018938, -0.015456, 0.0059659, -0.00097101, 9.1685e-05, -4.2522e-06, -4.2666e-08),
    13: (-11.392, 0.0048847, -0.0084754, 0.0026839, -0.00050412, 5.3226e-05, -2.6836e-06, 4.7876e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.822, 0.2, 1.5439),  # 1
    (0.0, 0.228, 1.5439),  # 2: stop
    (5.117, 0.049, None),
    (4.355, 0.199, 1.6448),
    (2.808, 0.457, None),  # 5
    (9.798, 0.503, 1.5439),
    (-5.205, 0.286, None),
    (-4.728, 0.384, 2.1021),
    (-7.411, 0.39, None),
    (3.177, 0.437, 1.713),  # 10
    (10.203, 1.009, None),
    (-1.471, 0.36, 1.5352),
    (-17.404, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.139, None),  # 15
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
lens = build(ROWS, angle=41.49)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
