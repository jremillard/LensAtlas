"""Miniature camera lens, 6 elements, 3.42 mm, f/1.7. RayOptics 0.9.12.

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
EPD = 2.01176

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (12.466473, 0.0189736, -0.0236261, 0.00605381, -0.00353279, 0.0, 0.0),
    2: (-50.0, 0.0207038, -0.0214762, 0.00351469, 0.000139755, 0.0, 0.0),
    4: (-5.0659, -0.0108458, 0.00686963, -0.0195561, 0.0164355, 0.0, 0.0),
    5: (-4.806836, -0.0296702, -0.0215468, -0.00760562, 0.0016502, 0.0, 0.0),
    6: (8.283914, -0.0708836, -0.0275883, -0.0286113, -0.00725414, 0.0, 0.0),
    7: (-33.99858, -0.0202957, 0.000676633, -0.000897272, -6.57999e-05, 0.0, 0.0),
    8: (-20.538144, -0.0177104, 0.00514043, 0.00398472, -0.00189812, 0.0, 0.0),
    9: (-20.871821, 0.0179039, -0.0103788, -0.00118451, -0.000256206, 0.0, 0.0),
    10: (-16.561281, 0.00197141, 0.0110928, -0.00513939, -0.000688328, 0.000556875, -6.46369e-05),
    11: (-2.333164, -0.0334938, 0.00434909, -0.00106711, 0.000617426, 0.000540237, -0.000127675),
    12: (-3.517746, -0.0366543, 0.00759381, 0.000373524, -0.000893901, 0.000188845, -1.19886e-05),
    13: (-3.031012, -0.0476207, 0.0156733, -0.00360832, 0.000110151, 4.77665e-05, -4.02102e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.2866, 0.469119, 1.565),  # 1
    (-5.99538, 0.05, None),
    (0.0, 0.0, None),
    (1.76211, 0.3, 1.583),
    (1.43853, 0.640983, None),  # 5
    (-4.76534, 0.3, 1.607),
    (4.1608, 0.05, None),
    (3.57443, 0.978416, 1.565),
    (-6.73755, 0.189064, None),
    (-2.10986, 0.78978, 1.565),  # 10
    (-1.1401, 0.05, None),
    (1.16736, 0.519417, 1.565),
    (0.78985, 0.7, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.756036, None),  # 15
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
