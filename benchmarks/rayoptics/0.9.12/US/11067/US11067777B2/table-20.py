"""Miniature camera lens, 7 elements, 1.27 mm, f/1.45. RayOptics 0.9.12.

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
EPD = 0.866173

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-38.7584, -0.001327, -8.2445e-06, -3.1345e-06, 1.0872e-06, -3.565e-08),
    2: (-0.8552, 0.0022914, 0.0069544, 0.0034973, -0.00090223, 2.1724e-05),
    3: (0.2623, -0.00095326, -0.009526, -0.0010899, -0.010381, 0.0),
    4: (1.5951, 0.014004, -0.0018193, -0.020301, -0.0072507, 0.0),
    5: (14.9651, -0.0090888, -0.012943, -0.01887, -0.00055396, 0.0),
    6: (-36.068, 0.011879, -0.011592, -0.0019823, -0.0060496, 0.0),
    8: (0.7685, -0.0044789, 0.0031693, 0.0, 0.0, 0.0),
    9: (1.3811, -0.025441, 0.023314, 0.010383, -0.0034136, 0.0),
    10: (-55.3539, -0.1283, 0.030899, -0.017617, -0.009969, 0.0),
    11: (-8.2422, -0.057828, 0.058244, -0.023368, 0.0012744, 0.0),
    12: (-13.2311, 0.00066495, 0.013721, -0.0013929, -0.0032406, 0.0),
    13: (-3.677, -0.032138, -0.020216, 0.0016856, 0.001677, 0.0),
    14: (5.8281, -0.051028, -0.058151, 0.011969, 0.0044432, 0.0),
    15: (0.0, -0.10022, 0.012537, -0.00081711, 0.00043304, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.896, 0.25, 1.54),  # 1
    (0.9447, 2.1701, None),
    (1.9368, 0.3209, 1.55),
    (2.6622, 0.3992, None),
    (-8.3579, 0.239, 1.67),  # 5
    (-11.3173, 0.2739, None),
    (0.0, -0.2542, None),
    (2.2104, 0.7111, 1.55),
    (-2.7947, 0.4838, None),
    (3.1953, 0.26, 1.67),  # 10
    (1.2786, 0.0438, None),
    (1.8359, 1.1449, 1.54),
    (-1.4276, 0.34, None),
    (-4.7884, 0.25, 1.67),
    (3.6453, 0.8676, None),  # 15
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
lens = build(ROWS, angle=75.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
