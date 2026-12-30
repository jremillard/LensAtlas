"""Wide-angle lens, 6 elements, 2.918 mm, f/2.15. RayOptics 0.9.12.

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
EPD = 1.35721

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (2.1127, 0.11228, -0.037109, 0.014955, -0.0047979, 0.0011781, -0.00019867, 1.4653e-05, 0.0, 0.0),
    3: (57.206, 0.16311, -0.031897, 0.021465, -0.0036603, 0.0027388, 0.00053298, -0.00096016, 0.0, 0.0),
    5: (1.0121, 0.069851, -0.026522, 0.13315, -0.12673, -0.27958, 0.81962, -0.58125, 0.0, 0.0),
    6: (22.686, 0.047418, 0.036676, -0.29137, 1.4505, -3.5551, 4.5373, -2.3279, 0.0, 0.0),
    7: (97.454, -0.024104, -0.037267, -0.12765, 0.32444, -0.59418, 0.46996, -0.057148, 0.0, 0.0),
    8: (1.6777, -0.20686, 0.47206, -1.0761, 1.5677, -1.3599, 0.61153, -0.097321, 0.0, 0.0),
    9: (76.949, -0.33587, 0.42734, -0.84069, 0.87173, -0.0089404, -0.96024, 1.0027, -0.36227, 0.0),
    10: (-73.062, -0.067871, 0.033163, -0.088733, 0.16675, -0.16641, 0.11305, -0.044198, 0.0068069, 0.0),
    11: (-1.2588, -0.126, 0.082327, -0.055683, 0.12774, -0.12588, 0.051236, -0.0060187, -0.0012552, 0.00027855),
    12: (-4.1465, -0.26247, 0.28898, -0.3528, 0.37269, -0.24031, 0.093404, -0.021858, 0.0028645, -0.00016225),
    13: (33.132, -0.10651, -0.011831, 0.04092, -0.018889, -0.0025809, 0.0047254, -0.0015322, 0.00021249, -1.115e-05),
    14: (-5.7706, -0.053528, 0.0071597, 0.0069688, -0.0051242, 0.0016605, -0.00030984, 3.4181e-05, -2.078e-06, 5.3672e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.644, None),  # 1
    (-4.951, 0.554, 1.5661),
    (-15.286, 1.09, None),
    (0.0, -0.199, None),  # 4: stop
    (1.912, 0.331, 1.5346),  # 5
    (4.443, 0.225, None),
    (9.722, 0.695, 1.5444),
    (-2.016, 0.085, None),
    (24.589, 0.25, 1.67),
    (4.934, 0.9, None),  # 10
    (-2.108, 0.662, 1.5346),
    (-0.677, 0.067, None),
    (14.181, 0.354, 1.5661),
    (0.716, 0.55, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.199, None),  # 16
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
lens = build(ROWS, angle=51.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
