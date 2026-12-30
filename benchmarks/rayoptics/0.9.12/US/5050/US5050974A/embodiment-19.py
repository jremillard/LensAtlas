"""Endoscope objective, 7 elements, 1 mm, f/3.821. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.261712

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.027612, -0.0029431),
    16: (0.0, -0.01399, -0.0037958),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.7641, 0.3318, 1.883),  # 1
    (0.5903, 0.2455, None),
    (3.2669, 0.3517, 1.84666),
    (-1.3331, 0.0664, None),
    (0.0, 0.0664, None),  # 5
    (-1.2398, 0.1991, 1.80518),
    (1.7384, 0.6967, 1.51633),
    (-0.8023, 0.0664, None),
    (7.1278, 0.1725, 1.84666),
    (1.7921, 0.8958, 1.51633),  # 10
    (-1.6209, 0.1393, None),
    (0.0, 0.2654, 1.51633),
    (0.0, 0.4645, 1.52),
    (0.0, 0.2654, 1.51633),
    (0.0, 0.2554, None),  # 15
    (2.5348, 0.6172, 1.51633),
    (-35.561, 0.2346, None),
    (0.0, 1.2409, 1.54869),
    (0.0, 0.2654, 1.51633),
    (0.0, -0.1387154, None),  # 20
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
lens = build(ROWS, angle=59.989)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
