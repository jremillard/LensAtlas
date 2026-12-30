"""Wide-angle lens, 6 elements, 1.782 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 0.7425

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (36.964, 0.99103, -1.9122, 3.4211, -4.1727, 2.8072, -1.0381, 0.21229),
    3: (4.0678, 1.304, -0.61657, -9.4901, 73.716, -221.24, 297.28, -160.43),
    5: (-5.3918, 0.15905, -3.0749, 51.636, -564.76, 3418.0, -11019.0, 14601.0),
    6: (-13.932, -1.2753, 4.6147, -22.976, 85.4, -217.85, 295.61, -162.36),
    7: (50.02, -0.43793, -1.6404, 9.481, -32.22, 63.321, -87.667, 65.949),
    8: (-15.05, 0.17062, -2.3072, 10.545, -27.969, 42.667, -34.919, 12.129),
    9: (8.779, 0.47828, -1.2094, 2.8986, -3.6252, 1.6573, 0.46479, -0.50615),
    10: (-4.3093, 0.73259, -4.2863, 9.592, -11.795, 8.7419, -3.655, 0.64796),
    11: (65.839, 0.92224, -3.2961, 4.4365, -2.4596, -0.085024, 0.58244, -0.15263),
    12: (-1.631, 1.3639, -3.9163, 5.7412, -4.8635, 2.3919, -0.6422, 0.073727),
    13: (-2.3101, 0.25668, -3.5858, 7.3698, -7.5842, 4.2306, -1.2113, 0.13951),
    14: (-1.721, -0.93948, 1.046, -0.714, 0.3033, -0.079226, 0.011522, -0.00069878),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.778, None),  # 1
    (-6.271, 0.226, 1.5444),
    (2.418, 0.552, None),
    (0.0, -0.031, None),  # 4: stop
    (2.194, 0.644, 1.5444),  # 5
    (-1.09, 0.12, None),
    (5.279, 0.213, 1.64),
    (1.607, 0.199, None),
    (-3.58, 0.614, 1.5444),
    (-1.298, 0.032, None),  # 10
    (-11.064, 0.502, 1.5444),
    (-1.258, 0.035, None),
    (1.777, 0.323, 1.64),
    (0.64, 0.543, None),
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
lens = build(ROWS, angle=60.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
