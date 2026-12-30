"""Wide-angle lens, 6 elements, 2.23 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.55072

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-95.0, 0.45495, -0.67359, 0.83157, -0.69949, 0.37414, -0.11574, 0.015373, 0.0, 0.0),
    2: (2.0313, 0.67367, -0.83677, 0.35962, 1.4279, -2.5059, 1.3321, -0.20258, 0.0, 0.0),
    3: (0.6825, -0.022317, -0.023921, -0.85989, 3.9826, -7.5445, 6.8694, -2.3994, 0.0, 0.0),
    4: (3.0368, 0.030055, 0.0065384, 1.9162, -13.322, 61.48, -140.51, 135.44, 0.0, 0.0),
    6: (2.5105, 0.012279, -0.70502, 9.837, -89.548, 507.9, -1829.0, 4056.8, -5047.1, 2688.9),
    7: (2.7834, -0.30351, -0.46873, 8.2975, -52.608, 201.28, -493.33, 750.1, -640.23, 233.26),
    8: (5.0, -0.58523, -0.61364, 10.416, -51.082, 154.91, -305.03, 377.19, -264.0, 79.349),
    9: (-17.1498, -0.20151, -1.1919, 7.563, -22.819, 43.964, -55.444, 44.124, -20.046, 3.9559),
    10: (5.0, 0.13164, -1.2435, 4.4878, -9.7326, 14.051, -13.461, 8.1735, -2.8362, 0.42503),
    11: (-0.1577, -0.2585, 1.0779, -2.4977, 4.1637, -4.6494, 3.3466, -1.4373, 0.32485, -0.028595),
    12: (-11.9173, -0.39589, 0.1184, 0.36999, -0.90831, 1.0345, -0.70631, 0.2902, -0.064968, 0.0060281),
    13: (-3.7079, -0.266, 0.25671, -0.18675, 0.09356, -0.031426, 0.0067406, -0.00085076, 5.2977e-05, -9.3544e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-4.6728, 0.25, 1.54),  # 1
    (3.1321, 0.1706, None),
    (1.5685, 0.3946, 1.67),
    (1.9904, 0.28, None),
    (0.0, 0.05, None),  # 5
    (3.4018, 0.5655, 1.55),
    (-1.9335, 0.1264, None),
    (-15.3031, 0.2505, 1.67),
    (3.6899, 0.0589, None),
    (16.0991, 0.9127, 1.55),  # 10
    (-1.3041, 0.3183, None),
    (1.335, 0.5094, 1.54),
    (0.7432, 0.5097, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5005, None),  # 15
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
lens = build(ROWS, angle=58.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
