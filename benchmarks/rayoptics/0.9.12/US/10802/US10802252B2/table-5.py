"""Miniature camera lens, 6 elements, 3.653 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 1.66319

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.17941, -0.017362, -0.019833, -0.033166, -0.011474, -0.053392, -0.051256, 0.049245),
    3: (15.753, -0.055931, 0.0031532, -0.018682, -0.048946, -0.052864, 0.027992, 0.04643),
    4: (70.952, -0.024558, 0.0054106, -0.016613, -0.04227, -0.028031, 0.0036467, -0.0051654),
    5: (-64.194, -0.041256, -0.072225, -0.012815, -0.025897, -0.0030563, 0.00019422, -0.0018888),
    6: (-44.843, -0.017842, 0.03261, -0.017258, 0.04057, 0.051575, -0.0095389, -0.019668),
    7: (12.655, 0.012956, 0.073403, 0.058581, -0.019019, -0.013471, 0.028774, 0.18716),
    8: (-63.657, -0.20427, 0.071581, -0.077776, -0.028087, 0.066006, 0.069383, -0.14333),
    9: (-30.142, -0.19478, 0.049098, -0.0085166, -0.014778, 0.0074766, 0.031561, -0.019372),
    10: (95.101, -0.032039, -0.049009, 0.018292, -0.0086606, -0.00083218, 0.0051393, -0.0015471),
    11: (-5.5421, 0.0021844, 0.016839, -0.016525, 0.0032619, 0.00067888, -0.00051522, 7.9942e-05),
    12: (-6.1562, -0.06513, 0.010826, 0.0004975, -1.1962e-07, 5.7469e-06, 1.1178e-06, -1.0703e-06),
    13: (-45.436, -0.034555, 0.0022092, -0.0010234, 4.2888e-05, -4.6959e-05, 1.94e-05, -1.6638e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3938, 0.08, 1.5441),  # 1
    (0.0, 0.327, 1.5441),  # 2: stop
    (10.9419, 0.032, None),
    (11.8467, 0.222, 1.5441),
    (10.6498, 0.068, None),  # 5
    (16.9076, 0.4, 1.8929),
    (4.7804, 0.327, None),
    (4.8488, 0.231, 1.6713),
    (3.8701, 0.311, None),
    (16.8177, 0.749, 1.5441),  # 10
    (-1.203, 0.32, None),
    (-1.0848, 0.23, 1.5352),
    (3.5271, 0.147, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.5, None),  # 15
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
lens = build(ROWS, angle=38.955)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
