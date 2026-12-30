"""Miniature camera lens, 5 elements, 3.632 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 1.91141

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.56895, 0.0078844, 0.0077456, -0.036708, 0.028799, 0.00075249, -0.14485, 0.13378),
    3: (-165.43, -0.023694, -0.059362, 0.040741, -0.057775, 0.053863, 0.053407, -0.031798),
    4: (-538.56, -0.03065, -0.070756, 0.1201, -0.067939, 0.07224, 0.011917, -0.026352),
    5: (-0.40909, -0.018926, 0.02293, 0.057662, -0.082444, 0.075386, -0.0011097, -0.018408),
    6: (-14.684, -0.0070097, -0.0045025, 0.018693, 0.0, 0.0, 0.0, 0.0),
    7: (17.11, -0.032237, -0.00036052, 0.0040023, 0.0, 0.0, 0.0, 0.0),
    8: (1.7011, 0.011772, -0.050052, 0.054622, -0.019319, 4.4733e-06, 0.00053842, 0.0019409),
    9: (-4.4497, -0.11327, 0.046664, -0.015077, 0.011005, -0.0011498, -0.00014936, -0.00030432),
    10: (5.9229, -0.12486, 0.023992, 0.00028582, -0.00049762, 6.1286e-06, 1.3083e-05, -2.5123e-06),
    11: (-6.5967, -0.06593, 0.020365, -0.0053657, 0.0007852, -4.1459e-05, -3.6754e-06, 4.5662e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.71004, 0.15, 1.5441),  # 1
    (0.0, 0.45, 1.5441),  # 2: stop
    (-14.23757, 0.05, None),
    (12.56709, 0.36, 1.6355),
    (2.16674, 0.3, None),  # 5
    (15.79575, 0.64, 1.5441),
    (-5.26527, 0.445, None),
    (-1.99996, 0.35, 1.5441),
    (-0.7908, 0.05, None),
    (5.54594, 0.445, 1.5441),  # 10
    (0.77532, 0.5, None),
    (0.0, 0.3, 1.5441),
    (0.0, 0.505, None),  # 13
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
lens = build(ROWS, angle=37.65)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
