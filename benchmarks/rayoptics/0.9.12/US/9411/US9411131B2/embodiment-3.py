"""Miniature camera lens, 6 elements, 3.41 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 1.89444

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (17.21715, 0.000949691, -0.012844, -0.00401831, 0.00143968, 0.0, 0.0),
    2: (-1.163963, 0.0199939, -0.00834662, -0.00873713, 0.00721924, 0.0, 0.0),
    4: (-6.508204, 0.0155525, 0.00198405, -0.0160859, 0.0165413, 0.0, 0.0),
    5: (-7.148286, -0.0275884, -0.0371821, 0.00187766, -0.00639579, 0.0, 0.0),
    6: (3.84376, -0.0525772, -0.077788, 0.0198523, -0.0359274, 0.0, 0.0),
    7: (-33.691666, -0.00431395, -0.0103052, 0.00244174, 3.47042e-05, 0.0, 0.0),
    8: (-34.864589, 0.00870535, 0.00428171, -0.00190627, 0.000130895, 0.0, 0.0),
    9: (28.303501, -0.0366696, -0.00323338, 7.22243e-05, 0.00012796, 0.0, 0.0),
    10: (25.617079, -0.00278838, 0.00307224, -0.00275941, -0.000673084, 0.000770838, -0.000191247),
    11: (-2.655519, -0.0161932, 0.00705722, 0.000714135, -0.000292983, -3.36043e-05, 2.20027e-05),
    12: (-20.157262, -0.0238904, -0.00609639, 0.00175471, 0.000259934, -8.16052e-05, 4.33474e-06),
    13: (-3.95828, -0.0440998, 0.0105125, -0.00240215, 0.000121236, 2.78226e-05, -2.84058e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.97426, 0.496431, 1.565),  # 1
    (-6.15514, 0.05, None),
    (0.0, 0.002361, None),
    (2.04468, 0.324758, 1.565),
    (1.93884, 0.615634, None),  # 5
    (-3.22426, 0.3, 1.607),
    (6.42088, 0.05, None),
    (4.5411, 1.1937, 1.565),
    (-10.4719, 0.162917, None),
    (-12.8231, 0.724083, 1.565),  # 10
    (-1.13294, 0.05, None),
    (2.69118, 0.688028, 1.565),
    (0.92239, 0.6, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.534576, None),  # 15
]


def build(table, epd=EPD, angle=0.0, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
lens = build(ROWS, angle=35.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
