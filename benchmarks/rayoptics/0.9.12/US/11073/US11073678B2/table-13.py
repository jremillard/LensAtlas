"""Miniature camera lens, 4 elements, 2.1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.520124

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.1429, 0.066925, -0.027489, 0.0071919, -0.0010273, 5.9839e-05, 0.0),
    2: (-26.8144, 0.051807, -0.03669, 0.016372, -0.0042085, 0.00055814, -2.9059e-05),
    4: (20.3667, -0.19607, 0.1847, -0.10192, -1.2674, 2.7884, -1.7473),
    5: (7.9284, -0.15153, 0.063803, -0.49457, 0.74055, -0.59016, 0.18607),
    6: (0.0, 0.18882, -0.25719, 0.21884, -0.12943, 0.040084, -0.0047204),
    7: (-4.1466, -0.0489, 0.067884, 0.038017, -0.051088, 0.01676, -0.001797),
    8: (-1.4426, -0.36605, 0.19925, -0.1292, 0.05797, -0.012466, 0.0010053),
    9: (-3.2277, -0.15304, 0.060152, -0.018197, 0.0032496, -0.00031456, 1.6805e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.0368, 0.5075, 1.64),  # 1
    (-3.4988, 0.7039, None),
    (0.0, 0.3057, None),
    (18.8386, 0.6511, 1.55),
    (29.4088, 0.1894, None),  # 5
    (13.9462, 0.827, 1.55),
    (-0.8184, 0.05, None),
    (1.1716, 0.3903, 1.67),
    (0.545, 0.5113, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.554, None),  # 11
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
lens = build(ROWS, angle=49.63)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
