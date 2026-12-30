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
EPD = 0.519296

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.369, 0.063895, -0.024233, 0.0057814, -0.00076857, 4.2869e-05, 0.0),
    2: (-20.0041, 0.061902, -0.040619, 0.016464, -0.0039409, 0.00050165, -2.5697e-05),
    4: (20.3667, -0.17268, 0.11029, -0.2189, -0.40444, 1.2297, -0.8324),
    5: (7.9284, -0.10403, -0.087921, -0.17452, 0.33753, -0.32644, 0.11469),
    6: (0.0, 0.21553, -0.32842, 0.3159, -0.19548, 0.061821, -0.007418),
    7: (-4.177, -0.014164, -0.01276, 0.093298, -0.052513, 0.0077806, 0.00021718),
    8: (-1.3472, -0.38102, 0.17702, -0.099093, 0.049892, -0.012889, 0.0012491),
    9: (-3.1844, -0.16447, 0.064192, -0.016176, 0.0018627, 1.8658e-05, -1.559e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.1038, 0.499, 1.67),  # 1
    (-3.6577, 0.7129, None),
    (0.0, 0.2963, None),
    (20.2277, 0.6709, 1.55),
    (-65.9211, 0.2207, None),  # 5
    (20.4767, 0.8272, 1.55),
    (-0.7493, 0.05, None),
    (1.1449, 0.3527, 1.67),
    (0.5032, 0.4899, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.5703, None),  # 11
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
lens = build(ROWS, angle=49.74)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
