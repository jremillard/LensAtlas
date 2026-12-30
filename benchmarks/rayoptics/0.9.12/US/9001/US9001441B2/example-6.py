"""Camera lens, 6 elements, 10.3 mm, f/2.91. RayOptics 0.9.12.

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
EPD = 3.53952

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.5963, 0.00027434, 4.0423e-06, 1.7001e-07, 1.0858e-08),
    14: (-12.0203, -0.00030335, 1.0309e-05, -1.5359e-07, 1.0836e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (160.4134, 1.52, 1.51633),  # 1
    (-160.4538, 2.1336, None),
    (23.9005, 1.1, 1.58313),
    (4.468, 3.19, None),
    (8.8845, 3.0, 1.7495),  # 5
    (59.7352, 0.3, None),
    (0.0, 1.7, None),
    (0.0, 1.05, None),
    (0.0, 1.25, None),
    (-10.3948, 1.0, 1.8081),  # 10
    (53.0153, 2.7, 1.755),
    (-10.8113, 0.4, None),
    (22.9281, 2.99, 1.59201),
    (-14.0952, 10.5627, None),
    (0.0, 0.5, 1.51633),  # 15
    (0.0, 1.11, None),
    (0.0, 1.59, 1.51633),
    (0.0, 0.3, None),
    (0.0, 0.7, 1.51633),
    (0.0, 0.6862, None),  # 20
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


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
# From surface 14, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[13:-1])
lens = build(ROWS, angle=39.305)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
