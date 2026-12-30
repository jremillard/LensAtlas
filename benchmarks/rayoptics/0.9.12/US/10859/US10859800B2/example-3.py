"""Miniature camera lens, 5 elements, 3.99 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.9

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.04186112, -0.00576322, -0.002672447, -0.02845398, 0.02699524, -0.0305675, 0.0, 0.0),
    3: (0.0, -0.3929316, 0.7598335, -0.7917816, 0.3457254, -0.04841825, 0.0, 0.0),
    4: (0.0, -0.4419358, 1.073598, -1.142317, 0.6012876, -0.1078655, 0.0, 0.0),
    5: (2.692548, -0.1624167, 0.5073494, -0.5203484, 0.3051486, -0.03467813, 0.0, 0.0),
    6: (-22.78622, -0.1351151, -0.1319718, 0.4332744, -0.7443387, 0.6188508, -0.1627232, 0.0),
    7: (0.0, -0.09527946, -0.1124166, 0.18631, -0.2425444, 0.1717888, -0.0347128, 0.0),
    8: (1.235409, -0.06981845, 0.2818156, -0.5191439, 0.4571964, -0.1752398, 0.01871747, 0.001925167),
    9: (-1.790604, 0.03307993, -0.003772421, -0.1732586, 0.2727359, -0.1617803, 0.04311316, -0.004375018),
    10: (0.0, 0.2587836, -0.4226901, 0.2674038, -0.07928832, 0.0009254363, 0.004578216, -0.0006756438),
    11: (0.0, 0.2679405, -0.3988646, 0.2683288, -0.1097681, 0.02683413, -0.003544283, 0.000193544),
    12: (0.1492406, -0.2097243, 0.01360395, 0.02819196, -0.01063559, 0.001693992, -0.0001288808, 3.788195e-06),
    13: (-5.984861, -0.1295687, 0.04567583, -0.01359176, 0.0037716, -0.0007392429, 7.731902e-05, -3.162844e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.27, None),  # 1
    (1.585, 0.64829, 1.548),
    (5.79685, 0.04354, None),
    (5.62707, 0.228, 1.661),
    (3.31593, 0.37372, None),  # 5
    (6.48151, 0.36035, 1.535),
    (11.92532, 0.3668, None),
    (-2.70723, 0.46994, 1.535),
    (-1.60204, 0.02, None),
    (0.0, 0.40143, 1.661),  # 10
    (0.0, 0.23914, None),
    (3.56715, 0.51206, 1.535),
    (1.29781, 0.2, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.73341, None),  # 15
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
lens = build(ROWS, angle=38.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
