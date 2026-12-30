"""Miniature camera lens, 5 elements, 3.816 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 2.00815

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.86759, 0.012023, -0.0046045, -0.033458, 0.041005, 0.0088762, -0.15201, 0.1025),
    3: (-454.47, -0.041819, -0.067246, 0.037634, -0.059607, 0.049968, 0.046079, -0.041423),
    4: (119.43, -0.024686, -0.084559, 0.11848, -0.063233, 0.076654, 0.012097, -0.031586),
    5: (0.27057, -0.0069241, 0.031396, 0.063328, -0.077813, 0.079283, 0.0028929, -0.013551),
    6: (-411.6, -0.012914, -0.010187, 0.018485, 0.0, 0.0, 0.0, 0.0),
    7: (-72.716, -0.011487, 0.011134, 0.003742, 0.0, 0.0, 0.0, 0.0),
    8: (1.1474, 0.0075871, -0.040194, 0.058991, -0.018543, -0.0012172, -0.0012343, 0.00054304),
    9: (-4.2813, -0.11581, 0.046431, -0.015514, 0.010867, -0.0011005, -5.2043e-05, -0.00022753),
    10: (5.7526, -0.12565, 0.024357, 0.00039315, -0.00047095, 1.1723e-05, 1.3332e-05, -2.9767e-06),
    11: (-6.4928, -0.067052, 0.020099, -0.0053892, 0.00078402, -4.1807e-05, -3.7905e-06, 4.2913e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.54221, 0.12, 1.5441),  # 1
    (0.0, 0.52, 1.5441),  # 2: stop
    (-12.75467, 0.05, None),
    (12.90064, 0.26, 1.6355),
    (2.22425, 0.34, None),  # 5
    (33.00891, 0.37, 1.5441),
    (-11.003, 0.485, None),
    (-2.15212, 0.59, 1.5441),
    (-0.79044, 0.055, None),
    (5.7622, 0.41, 1.5441),  # 10
    (0.755, 0.5, None),
    (0.0, 0.3, 1.5441),
    (0.0, 0.5, None),  # 13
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
lens = build(ROWS, angle=36.35)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
