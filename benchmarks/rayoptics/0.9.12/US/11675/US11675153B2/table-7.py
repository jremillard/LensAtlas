"""Wide-angle lens, 7 elements, 4.22 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.50714

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (12.438, -0.00445, 4e-05, -6.21e-06, 6.72e-07, -2.04e-08),
    14: (27.743, -0.0035, 8.4e-05, -2.19e-06, 1.67e-07, -4.4e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.85, 2.63, 1.76),  # 1
    (4.28, 2.79, None),
    (-59.56, 0.8, 1.55),
    (4.44, 1.0, None),
    (12.19, 3.92, 2.0),  # 5
    (164.62, 0.81, None),
    (0.0, 0.44, None),
    (10.36, 3.6, 1.6),
    (-3.39, 0.79, 1.72),
    (-7.57, 0.1, None),  # 10
    (13.58, 2.85, 1.5),
    (-8.63, 1.7, None),
    (-20.17, 1.2, 1.68),
    (-400.0, 1.95, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 3.02, None),  # 16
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
lens = build(ROWS, angle=67.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
