"""Wide-angle lens, 6 elements, 3.491 mm, f/1.74. RayOptics 0.9.12.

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
EPD = 2.00632

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-46.975, 0.07905, -0.016367, 0.0038563, 0.0027635, -0.0044525, 0.0030929, -0.0011869, 0.00024691, -2.2041e-05),
    3: (39.165, 0.15306, -0.055643, 0.073401, -0.091097, 0.098586, -0.074361, 0.03757, -0.011267, 0.0015718),
    5: (-1.7367, 0.037172, -0.033955, 0.095735, -0.2184, 0.30009, -0.24082, 0.10206, -0.016946, -0.00019666),
    6: (-96.836, -0.018398, -0.0047328, -0.036798, 0.10221, -0.15837, 0.14128, -0.061433, 0.0045189, 0.0041025),
    7: (99.0, -0.019709, -0.0055459, -0.10924, 0.36133, -0.68518, 0.78057, -0.52706, 0.19243, -0.02862),
    8: (2.2232, -0.086469, 0.076194, -0.13264, 0.054521, 0.16537, -0.30201, 0.22863, -0.086565, 0.013526),
    9: (98.996, -0.18506, 0.10372, -0.20613, 0.19668, -0.063696, -0.033873, 0.034774, -0.0080735, 0.0),
    10: (7.4779, -0.1079, 0.045351, -0.04141, 0.0017766, 0.048637, -0.059137, 0.035684, -0.011177, 0.0014353),
    11: (-31.164, -0.045205, 0.0071549, 0.0024448, 0.014043, -0.043359, 0.045905, -0.022107, 0.0049661, -0.00042058),
    12: (-3.5096, -0.11164, 0.13377, -0.17414, 0.1563, -0.090367, 0.032961, -0.0071932, 0.0008501, -4.1737e-05),
    13: (-99.0, -0.058993, -0.0043458, 0.018954, -0.013238, 0.005155, -0.0012163, 0.00017184, -1.3324e-05, 4.3417e-07),
    14: (-4.1634, -0.060404, 0.028332, -0.0103, 0.0026099, -0.0004518, 5.1955e-05, -3.7865e-06, 1.5802e-07, -2.8732e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.069, None),  # 1
    (-5.347, 0.279, 1.5444),
    (-9.474, 0.79, None),
    (0.0, -0.182, None),  # 4: stop
    (2.415, 0.478, 1.5444),  # 5
    (15.074, 0.376, None),
    (-92.261, 0.586, 1.5444),
    (-3.196, 0.073, None),
    (-1030.3, 0.327, 1.661),
    (5.177, 0.295, None),  # 10
    (-5.018, 1.535, 1.5444),
    (-1.0, 0.103, None),
    (3.429, 0.554, 1.5385),
    (0.788, 0.76, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.414, None),  # 16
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
lens = build(ROWS, angle=48.1)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
