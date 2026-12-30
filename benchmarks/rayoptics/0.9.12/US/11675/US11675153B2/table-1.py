"""Wide-angle lens, 8 elements, 3.64 mm, f/2.72. RayOptics 0.9.12.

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
EPD = 1.33824

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (46.7, 0.0105, -0.00174, 0.000215, -1.96e-05, 1.24e-06, -5.33e-08, 1.47e-09, -2.33e-11, 1.62e-13),
    4: (0.46, 0.0104, -0.00158, 1.66e-05, 4.14e-05, -9.56e-06, 1.1e-06, -7.24e-08, 2.61e-09, -4e-11),
    15: (22.85, -0.00445, -4.74e-05, -6.13e-05, 1.37e-05, -1.64e-06, 9.67e-08, -2.16e-09, 0.0, 0.0),
    16: (-15.93, -0.000341, -0.000231, 1.61e-05, -7.73e-07, 1.78e-08, -2.04e-11, -3.7e-12, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.27, 0.8, 1.73),  # 1
    (5.59, 2.71, None),
    (-199.1, 0.8, 1.67),
    (4.9, 1.78, None),
    (8.73, 2.29, 2.0),  # 5
    (0.0, 0.72, None),
    (-7.37, 3.0, 1.5),
    (-10.29, 0.81, None),
    (0.0, 0.54, None),
    (10.44, 2.36, 1.6),  # 10
    (-3.88, 0.5, 1.72),
    (-17.9, 0.1, None),
    (8.21, 2.3, 1.5),
    (-10.33, 2.88, None),
    (-30.34, 2.53, 1.81),  # 15
    (-79.04, 0.1, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.78, None),
    (0.0, 0.5, 1.52),
    (0.0, 0.83, None),  # 20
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
lens = build(ROWS, angle=69.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
