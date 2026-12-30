"""Camera lens, 6 elements, 10.5 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 3.64583

ASPHERES = {  # surface: K, A4, A6
    1: (-26.6383, -0.00218872, 6.31429e-05),
    2: (2.08397, -0.00326063, 2.84905e-05),
    3: (0.110583, 0.000275665, -1.47214e-05),
    4: (-67.4747, 0.00316266, -8.64586e-05),
    5: (-1.66566, -0.00371526, 0.000134066),
    6: (0.541702, -0.00962595, 0.000170734),
    8: (3.16668, 0.00462242, 0.00018158),
    9: (1.69035, 0.00527071, 0.000169765),
    10: (1.13673, 3.2295e-06, 2.93792e-05),
    11: (2.99335, -0.00240678, 7.59485e-05),
    12: (-9.39873, -0.00270967, 5.48169e-05),
    13: (-8.61644, -0.00190799, 9.68595e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (42.658, 1.15, 1.6968),  # 1
    (8.092, 2.75, None),
    (3.713, 1.55, 1.5924),
    (-32.881, 0.5, None),
    (5.257, 0.8, 1.80518),  # 5
    (3.116, 0.43, None),
    (0.0, 1.56, None),
    (-5.288, 1.2, 1.64),
    (-4.931, 0.59, None),
    (5.092, 1.65, 1.5924),  # 10
    (5.827, 1.37, None),
    (11.995, 1.0, 1.84666),
    (7.874, 3.44961, None),  # 13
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
out["bf"] = focus(lens)
lens = build(ROWS, angle=20.26)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
