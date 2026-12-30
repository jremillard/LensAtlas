"""Miniature camera lens, 3 elements, 1.919 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.783265

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (8.4794, -0.82047, 19.428, -335.7, 3283.5, -19302.0, 69529.0, -150370.0, 179310.0, -90635.0),
    3: (111.92, -0.99694, 30.961, -615.36, 8063.7, -70918.0, 411090.0, -1490700.0, 3036900.0, -2634500.0),
    5: (-0.88805, -0.25192, 2.6243, -62.254, 558.68, -2932.9, 9426.1, -17670.0, 17569.0, -7111.5),
    6: (-2.4191, 0.14969, -10.876, 105.09, -656.72, 2622.2, -6591.8, 10016.0, -8330.0, 2897.9),
    7: (-1.9603, -1.0573, 1.3831, -1.0898, 0.74793, -0.7632, 0.77348, -0.47805, 0.15327, -0.019787),
    8: (-3.3184, -0.64581, 1.0544, -1.3477, 1.3447, -1.009, 0.5316, -0.18112, 0.035502, -0.0030381),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.435, None),  # 1
    (2.445, 0.371, 1.5444),
    (-6.304, 0.064, None),
    (0.0, 0.591, None),  # 4: stop
    (-1.196, 0.536, 1.5444),  # 5
    (-0.503, 0.054, None),
    (0.881, 0.224, 1.64),
    (0.438, 0.629, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.263, None),  # 10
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
lens = build(ROWS, angle=42.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
