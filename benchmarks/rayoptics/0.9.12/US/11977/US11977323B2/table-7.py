"""Camera lens, 13 elements, 35.83 mm, f/2.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 13.1717

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -1.31063e-05, 2.43229e-08, 1.15265e-10, -4.05893e-13),
    20: (0.0, -9.87225e-06, -5.90682e-09, -5.30564e-11, -3.11497e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (60.601, 1.48, 1.73122),  # 1
    (19.002, 2.9, None),
    (175.708, 3.22, 1.90475),
    (-44.186, 1.84, None),
    (-28.498, 1.5, 1.92306),  # 5
    (-1621.147, 2.36, None),
    (223.118, 3.72, 1.95567),
    (-54.278, 3.89, None),
    (0.0, 3.11, None),
    (62.581, 3.78, 1.95024),  # 10
    (-47.175, 2.02, None),
    (-215.898, 2.0, 1.73062),
    (37.088, 4.73, None),
    (-51.553, 4.25, 1.49856),
    (-11.43, 2.0, 1.62687),  # 15
    (178.922, 0.5, None),
    (32.576, 5.94, 1.49696),
    (-27.819, 2.55, 2.00083),
    (-24.108, 1.0, None),
    (-36.587, 2.0, 1.92759),  # 20
    (-31.471, 1.38, None),
    (-59.334, 3.87, 1.49724),
    (-29.232, 8.77, None),
    (-21.535, 1.0, 1.5747),
    (-144.181, 20.8, None),  # 25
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
lens = build(ROWS, angle=31.13)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
