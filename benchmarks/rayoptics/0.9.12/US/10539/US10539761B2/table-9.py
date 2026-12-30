"""Miniature camera lens, 6 elements, 3.897 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 1.85628

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-9.8958, -0.052388, -0.02166, 0.0064862, -0.11522, 0.23645, -0.20771, 0.07066),
    3: (-6.4652, -0.027235, 0.014068, -0.23451, 0.38657, -0.36146, 0.17175, -0.027729),
    4: (-7.6098, 0.094808, 0.017027, -0.11149, 0.17483, -0.07837, -0.02135, 0.019197),
    5: (2.9857, -0.027807, 0.022959, 0.11254, -0.20149, 0.31527, -0.24081, 0.059563),
    6: (-125.44, -0.22182, -0.0085697, 0.068966, -0.032628, -0.02043, 0.025034, -0.01331),
    7: (15.416, -0.17432, 0.0084297, 0.017732, -0.0017536, -0.00022439, -0.0042578, 0.0025819),
    8: (1.7927, 0.10364, -0.069196, 0.0030728, 0.0059996, -0.0018217, -0.0032344, 0.0028025),
    9: (-3.8847, -0.075713, 0.015117, -0.0066948, -0.0015958, -0.00022853, 5.5464e-05, 9.7314e-05),
    10: (1.207, -0.052202, 0.0068074, -0.0035213, -0.00059059, 0.00020029, 6.2522e-05, -1.8628e-05),
    11: (14.194, -0.0018497, -0.013246, 0.0004393, 0.00031173, 4.5565e-05, 1.8513e-06, 4.1719e-06),
    12: (-0.50366, -0.037307, 0.0074793, 0.001243, 2.252e-06, -3.6185e-07, -2.5512e-07, -1.3199e-06),
    13: (-22.49, -0.047058, 0.013463, -0.0015534, -3.475e-05, 1.0445e-05, 1.1224e-06, -1.6385e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.3753, 0.03, 1.9537),  # 1
    (0.0, 0.2, 1.9537),  # 2: stop
    (1.4781, 0.03, None),
    (1.5802, 0.573, 1.6204),
    (-6.2133, 0.587, None),  # 5
    (26.8595, 0.247, 1.6713),
    (5.706, 0.38, None),
    (-2.2808, 0.628, 1.5449),
    (-1.6961, 0.03, None),
    (3.7819, 0.682, 1.5352),  # 10
    (-7.4675, 0.639, None),
    (-1.7887, 0.23, 1.5352),
    (3.9006, 0.156, None),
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
lens = build(ROWS, angle=37.84)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
