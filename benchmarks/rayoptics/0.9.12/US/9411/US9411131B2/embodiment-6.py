"""Miniature camera lens, 6 elements, 3.408 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 1.42

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-9.690012, 0.0105589, -0.0572757, 0.0184626, -0.0773362, 0.0, 0.0),
    3: (36.32293, -0.052212, -0.0486417, 0.00952386, -0.0464593, 0.0, 0.0),
    4: (-0.650766, -0.050278, -0.0262871, -0.0147042, 0.0117599, 0.0, 0.0),
    5: (5.727585, -0.0371271, 0.00365516, 0.00738554, 0.00232848, 0.0, 0.0),
    6: (-44.749031, -0.0130476, -0.00512597, 0.00206184, -0.00135137, 0.0, 0.0),
    7: (0.228574, 0.00344159, -0.00460924, -0.000750965, -0.000232002, 0.0, 0.0),
    8: (18.842408, -0.0420777, -0.00737499, -0.00216379, -0.000658047, 0.0, 0.0),
    9: (9.116297, 0.0403037, -0.00953185, 0.000521507, 0.000564967, 0.0, 0.0),
    10: (-50.0, -0.00414358, -0.000707317, 0.000558814, -3.57723e-05, -0.000136856, -5.7592e-05),
    11: (-7.083912, -0.035061, -0.00562341, 0.00162949, 5.756e-05, -0.000207819, 3.27006e-05),
    12: (-2.733238, -0.135902, -0.00338444, 0.00381361, 0.00107507, -0.000130084, -2.22776e-05),
    13: (-2.183834, -0.138907, 0.038416, -0.00691706, -0.000214617, 0.00029423, -2.99856e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.029668, None),  # 1
    (2.8954, 0.52156, 1.565),
    (-7.24759, 0.689145, None),
    (-1.48413, 0.23, 1.607),
    (-3.41132, 0.239872, None),  # 5
    (6.30964, 0.965044, 1.565),
    (-2.32431, 0.05, None),
    (19.2363, 0.282111, 1.64),
    (-5.58426, 0.05, None),
    (528.1766, 0.3, 1.583),  # 10
    (1.82622, 0.324626, None),
    (1.19176, 0.472858, 1.583),
    (0.9967, 0.5, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.225151, None),  # 15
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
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
