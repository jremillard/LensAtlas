"""Miniature camera lens, 3 elements, 1.74 mm, f/2.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.719008

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.25235, 0.075841, -4.6561, 37.1, -194.88, 613.33, -1133.6, 952.19, 0.0, 0.0),
    3: (300.39, -0.53448, 1.892, 29.824, -802.55, 6774.7, -26082.0, 39635.0, 0.0, 0.0),
    5: (1.2833, -3.8021, 61.493, -941.66, 10308.0, -77555.0, 382530.0, -1138600.0, 1800900.0, -1114000.0),
    6: (-1000.0, -8.3152, 92.106, -893.54, 6174.1, -28440.0, 83575.0, -147300.0, 139350.0, -53016.0),
    7: (-3.9549, -0.14023, -3.1846, 12.638, -26.085, 33.43, -27.347, 13.887, -3.9875, 0.49464),
    8: (-2.2862, -0.79904, 0.50586, 1.2649, -3.7646, 4.7674, -3.5117, 1.5481, -0.37938, 0.039824),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.355, None),  # 1
    (1.631, 0.34, 1.5444),
    (-9.783, 0.015, None),
    (0.0, 0.346, None),  # 4: stop
    (-1.247, 0.302, 1.5444),  # 5
    (-3.939, 0.24, None),
    (0.442, 0.37, 1.5444),
    (0.541, 0.848, None),  # 8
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
lens = build(ROWS, angle=44.7)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
