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
EPD = 0.329792  # from F/10, not given

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.0051289, -0.0067995, 0.089402, -0.33527, 0.74046, -0.99388, 0.74649, -0.27043),
    3: (-63.972, -0.012443, -0.26282, 1.1883, -2.9082, 4.1611, -3.233, 1.0046),
    4: (-51.426, -0.078224, 0.13793, 0.028985, -0.11405, 0.12567, -0.012527, -0.06082),
    5: (31.943, -0.10516, 1.0439, -5.8688, 20.973, -42.926, 46.711, -21.065),
    6: (93.02, -0.23175, 0.49502, -3.1248, 11.859, -25.523, 29.243, -13.751),
    7: (42.217, -0.17167, -0.020204, 0.31813, -0.78688, 1.0478, -0.63209, 0.14155),
    8: (21.399, -0.082979, 0.082851, -0.13856, 0.13224, -0.060878, 0.013131, -0.0010889),
    9: (-1.1131, 0.22428, -0.2259, 0.18541, -0.09263, 0.027326, -0.0044632, 0.0003045),
    10: (-20.959, -0.083187, 0.033172, -0.0050459, 0.00071469, -0.00014755, 1.9177e-05, -9.0794e-07),
    11: (-10.288, -0.07774, 0.036833, -0.014836, 0.0037949, -0.00060256, 5.3771e-05, -1.9198e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.338, 0.326, 1.5441),  # 1
    (0.0, 0.251, 1.5441),  # 2: stop
    (6.281, 0.059, None),
    (19.784, 0.225, 1.6614),
    (5.05, 0.349, None),  # 5
    (-8.248, 0.351, 1.6614),
    (-14.494, 0.32, None),
    (-12.399, 0.65, 1.5441),
    (-1.065, 0.314, None),
    (-2.641, 0.336, 1.5352),  # 10
    (1.657, 0.269, None),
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
lens = build(ROWS, angle=40.76)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
