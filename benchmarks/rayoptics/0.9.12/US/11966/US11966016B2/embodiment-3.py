"""Wide-angle lens, 6 elements, 1.95 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 0.8125

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (32.174, 0.66868, -1.0124, 1.4857, -1.6382, 1.0173, -0.32758, 0.053445),
    3: (-16.683, 0.96979, -0.67138, -0.52473, 8.8075, -22.604, 18.569, -2.4306),
    5: (-6.0619, 0.051724, 0.43723, -13.4, 129.77, -744.09, 2213.1, -2720.6),
    6: (-10.78, -1.296, 4.852, -17.576, 34.919, -32.692, -1.3304, 14.893),
    7: (34.898, -0.4899, -0.63153, 7.2008, -39.906, 104.34, -138.59, 78.437),
    8: (-17.037, 0.092637, -1.449, 6.621, -19.062, 32.075, -29.286, 11.432),
    9: (7.4282, 0.44623, -1.0299, 1.7587, 0.17615, -4.4777, 5.5175, -2.2469),
    10: (-4.3594, 0.41686, -2.2976, 5.1781, -7.7536, 7.8029, -4.3349, 0.95482),
    11: (83.434, 0.76855, -2.7459, 5.1048, -6.6101, 5.4552, -2.492, 0.47242),
    12: (-1.3579, 1.0908, -2.9763, 4.7191, -4.668, 2.7469, -0.88064, 0.11833),
    13: (-0.15542, 0.018957, -1.9885, 3.9478, -3.7996, 1.9282, -0.48546, 0.047067),
    14: (-1.9471, -0.65074, 0.67055, -0.43222, 0.17661, -0.04467, 0.0062982, -0.00037334),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.785, None),  # 1
    (-6.397, 0.231, 1.5444),
    (3.243, 0.554, None),
    (0.0, -0.022, None),  # 4: stop
    (2.593, 0.735, 1.5444),  # 5
    (-0.969, 0.02, None),
    (4.824, 0.222, 1.64),
    (1.597, 0.248, None),
    (-3.005, 0.58, 1.5444),
    (-1.539, 0.183, None),  # 10
    (-13.353, 0.528, 1.5444),
    (-1.448, 0.16, None),
    (4.002, 0.343, 1.64),
    (0.785, 0.312, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.214, None),  # 16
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
lens = build(ROWS, angle=59.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
