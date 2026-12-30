"""Telephoto lens, 6 elements, 15.27 mm. RayOptics 0.9.12.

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
EPD = 3.8564

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0829, -0.00049, -0.00026, 0.000249, -0.00015, 6.01e-05, -1.5e-05, 2.53e-06, -2.4e-07, 9.7733e-09),
    3: (99.0, 0.003159, -0.01265, 0.017791, -0.01282, 0.005062, -0.00103, 7.14e-05, 6.79e-06, -9.8458e-07),
    4: (-77.2613, 0.012683, -0.03659, 0.03959, -0.00972, -0.01494, 0.014286, -0.00537, 0.000962, -6.7665e-05),
    5: (99.0, -0.004, 0.017141, -0.05106, 0.10721, -0.12143, 0.076426, -0.02698, 0.005009, -0.000381),
    6: (1.4026, 0.001397, 0.087138, -0.16026, 0.17783, -0.13538, 0.069663, -0.02263, 0.004124, -0.00031864),
    7: (-0.3578, 0.002795, 0.089502, -0.14055, 0.13388, -0.09814, 0.056799, -0.02252, 0.005083, -0.00048088),
    8: (0.1865, -0.02454, 0.040722, -0.04479, 0.052465, -0.06141, 0.048224, -0.0215, 0.004951, -0.00045793),
    9: (-0.4376, -0.01521, 0.002995, -0.00821, 0.023397, -0.03337, 0.025688, -0.0109, 0.002399, -0.00021349),
    10: (14.43, -0.0009, -0.00728, 0.003883, -0.00795, 0.007374, -0.00404, 0.001399, -0.00029, 2.852e-05),
    11: (1.5314, -0.00883, 0.003946, -0.00627, -0.00121, 0.003926, -0.00239, 0.000743, -0.00013, 1.0194e-05),
    12: (-7.7071, -0.14663, 0.079648, -0.03371, -0.00163, 0.014618, -0.01022, 0.00354, -0.00064, 4.8358e-05),
    13: (-0.3009, -0.15248, 0.091531, -0.05252, 0.022092, -0.00464, -0.00058, 0.000624, -0.00015, 1.2364e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.2322, 0.6216, 1.55),  # 1
    (0.0, 1.6784, 1.55),  # 2: stop
    (-66755.8, 0.2525, None),
    (16.3429, 0.35, 1.55),
    (80.5481, 0.08, None),  # 5
    (-19.8009, 0.2282, 1.65),
    (6.0651, 0.0946, None),
    (3.8233, 0.4451, 1.55),
    (4.5387, 2.566, None),
    (-17.8026, 0.4088, 1.67),  # 10
    (-6.2976, 0.435, None),
    (6.1728, 0.28, 1.55),
    (2.8352, 2.7855, None),
    (0.0, 0.2, 1.52),
    (0.0, 3.019768, None),  # 15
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
lens = build(ROWS, angle=9.78)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
