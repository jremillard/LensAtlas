"""Miniature camera lens, 6 elements, 3.877 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 1.84639

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.9003, -0.058999, -0.03143, 0.01602, -0.11567, 0.23219, -0.21036, 0.073843),
    3: (-3.7241, -0.029273, 0.00048567, -0.23371, 0.39025, -0.36467, 0.16576, -0.02125),
    4: (-6.22, 0.10437, 0.01411, -0.11809, 0.17882, -0.068574, -0.017141, 0.0080462),
    5: (-80.482, -0.027777, 0.010867, 0.12611, -0.19528, 0.31151, -0.25265, 0.059422),
    6: (28.569, -0.18903, -0.0052572, 0.082253, -0.03416, -0.019908, 0.034775, -0.026916),
    7: (-98.987, -0.15284, 0.012424, 0.018674, 0.0026574, 6.5552e-05, -0.0054176, 0.0012111),
    8: (2.6368, 0.078053, -0.065406, 0.013476, 0.0080918, -0.0014672, -0.0028165, 0.0019829),
    9: (-3.7758, -0.085709, 0.019965, -0.0054657, -0.0020732, -0.00054092, 9.7202e-05, 0.00022667),
    10: (2.1048, -0.047688, 0.0037607, -0.0028383, -0.00070357, 0.00012154, 5.5842e-05, -1.1057e-05),
    11: (21.432, 0.0091185, -0.0099174, 0.00025935, 0.00021746, 3.1532e-05, 3.288e-06, 1.7016e-07),
    12: (-1.2646, -0.037897, 0.0098205, 0.0011543, -0.00010727, -3.142e-05, -3.191e-06, 8.1264e-07),
    13: (-8.8409, -0.052957, 0.014871, -0.0016778, -2.4034e-05, 1.0564e-05, 8.9794e-07, -1.3578e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0703, 0.076, 1.7225),  # 1
    (0.0, 0.154, 1.7225),  # 2: stop
    (1.5749, 0.031, None),
    (1.7883, 0.533, 1.5378),
    (-9.4265, 0.692, None),  # 5
    (-5.7505, 0.276, 1.6713),
    (1900.8978, 0.203, None),
    (-2.5099, 0.697, 1.5449),
    (-1.7201, 0.03, None),
    (3.3854, 0.601, 1.5352),  # 10
    (-9.6483, 0.72, None),
    (-1.8521, 0.23, 1.5352),
    (4.2636, 0.168, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.5, None),  # 15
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
lens = build(ROWS, angle=37.995)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
