"""Miniature camera lens, 5 elements, 3.29 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 0.330355  # from F/10, not given

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.0051584, -0.0063785, 0.089159, -0.33563, 0.74014, -0.99405, 0.74655, -0.27003),
    3: (-62.89, -0.012572, -0.26327, 1.1878, -2.9084, 4.1611, -3.2328, 1.0045),
    4: (-40.678, -0.078008, 0.13857, 0.029985, -0.11366, 0.12544, -0.013348, -0.061665),
    5: (31.747, -0.10329, 1.0449, -5.8687, 20.974, -42.924, 46.715, -21.065),
    6: (93.015, -0.23128, 0.4937, -3.125, 11.862, -25.52, 29.241, -13.764),
    7: (40.018, -0.17164, -0.019119, 0.31825, -0.78736, 1.0475, -0.63211, 0.14174),
    8: (18.902, -0.082818, 0.083208, -0.13832, 0.13231, -0.060863, 0.013133, -0.0010842),
    9: (-1.1136, 0.22431, -0.2259, 0.18544, -0.092606, 0.027336, -0.004461, 0.00030468),
    10: (-20.802, -0.083322, 0.033136, -0.0050426, 0.00071598, -0.00014744, 1.917e-05, -9.1324e-07),
    11: (-10.345, -0.077781, 0.036825, -0.014838, 0.0037949, -0.00060253, 5.3778e-05, -1.9219e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.339, 0.326, 1.5441),  # 1
    (0.0, 0.254, 1.5441),  # 2: stop
    (6.266, 0.059, None),
    (19.767, 0.222, 1.6614),
    (5.063, 0.351, None),  # 5
    (-8.248, 0.35, 1.6614),
    (-14.054, 0.322, None),
    (-12.167, 0.648, 1.5441),
    (-1.066, 0.311, None),
    (-2.642, 0.337, 1.5352),  # 10
    (1.658, 0.27, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.48, None),  # 13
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
lens = build(ROWS, angle=40.715)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
