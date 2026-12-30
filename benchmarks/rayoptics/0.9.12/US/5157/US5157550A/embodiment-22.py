"""Zoom lens, 9 elements, 7 to 28 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # entrance pupil diameter, d6, d8, d11, d18
    1: (2.5, 27.991, 0.8, 0.8, 13.006505),
    2: (5.0, 8.728, 10.083, 10.78, 13.006282),
    3: (10.0, 0.5, 0.5, 28.591, 13.006584),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -3.2926e-05, 1.8308e-07, -3.4804e-09),
    15: (0.0, 0.00036432, 5.71e-06, 3.2459e-07),
}  # fmt: skip


def rows(d6, d8, d11, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (26.765, 1.1, 1.6968),  # 1
        (11.508, 4.0, None),
        (-21.9263, 1.1, 1.6968),
        (17454.2482, 0.7, None),
        (329.6909, 1.7818, 1.80518),  # 5
        (-65.4528, d6, None),
        (55.6324, 2.4, 1.72916),
        (-65.1509, d8, None),
        (23.9611, 1.0, 1.80518),
        (13.3441, 5.2, 1.6968),  # 10
        (-104.0234, d11, None),
        (0.0, 1.6, None),
        (-5.4348, 1.3133, 1.72916),
        (-6.3666, 3.5178, None),
        (12.9207, 0.8, 1.7847),  # 15
        (5.9133, 0.95, None),
        (9.8846, 2.3498, 1.7725),
        (-30.7105, d18, None),  # 18
    ]


def build(table, epd=1.0, angle=0.0, distance=1e10):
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
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
lens = build(table, epd=epd, angle=31.15)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
