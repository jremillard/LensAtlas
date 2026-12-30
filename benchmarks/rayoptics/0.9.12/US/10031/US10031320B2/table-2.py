"""Miniature camera lens, 6 elements, 4 mm, f/1.869. RayOptics 0.9.12.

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
EPD = 2.14018

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.053, 0.066057, 0.05464, -0.2828, 0.68062, -0.86535, 0.50496, -0.11589),
    3: (59.612, -0.11656, 0.02991, 0.21219, -0.47271, 0.19695, 0.16556, -0.11695),
    4: (100.13, -0.17474, 0.34556, -0.18715, -0.062346, -0.12913, 0.45961, -0.24227),
    5: (-3.3348, -0.113, 0.30884, -0.17186, -0.14637, 0.26331, -0.023598, -0.05379),
    6: (-47.376, -0.087812, 0.001601, -0.10095, 0.11486, -0.027895, -0.10069, 0.031066),
    7: (25.284, -0.042172, -0.066776, -0.13635, 0.18399, -0.12846, 0.0049992, 0.0065972),
    8: (-15.533, -0.060105, 0.10171, -0.50543, 0.54676, -0.51659, 0.37457, -0.26456),
    9: (-2.3592, -0.022738, -0.03818, 0.068981, -0.10922, 0.071579, -0.046758, 0.021943),
    10: (-18.628, -0.33555, 0.035099, -0.0075204, -0.0096258, 0.007319, 0.008216, -0.0049895),
    11: (-87.998, -0.033825, -0.03926, 0.022246, -0.0042054, 0.0018736, -0.00062953, -8.5216e-06),
    12: (-3.6077, 0.046337, -0.021763, 0.0081098, -0.00079336, -0.00015017, -1.3941e-05, 8.6157e-06),
    13: (-113.03, -0.036199, -0.011371, 0.0065203, -0.0014905, 0.00022246, -3.1679e-05, 2.6267e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.41527, 0.254, 1.5441),  # 1
    (0.0, 0.361, 1.5441),  # 2: stop
    (8.59299, 0.107, None),
    (30.82747, 0.247, 1.651),
    (4.30034, 0.231, None),  # 5
    (7.90033, 0.388, 1.5441),
    (-9.72409, 0.436, None),
    (-1.66949, 0.247, 1.651),
    (-2.38997, 0.035, None),
    (4.37826, 0.34, 1.5441),  # 10
    (-3.80985, 0.249, None),
    (-1.67489, 0.39, 1.5352),
    (6.12142, 0.2, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.609, None),  # 15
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
lens = build(ROWS, angle=33.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
