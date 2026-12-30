"""Wide-angle lens, 6 elements, 3.252 mm, f/2.24. RayOptics 0.9.12.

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
EPD = 1.45179

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-30.679, 0.19228, -0.11912, -0.011322, 0.47745, -1.2314, 1.6098, -1.1824, 0.46203, -0.074847),
    3: (3.4842, 0.25792, 0.51219, -7.2201, 45.366, -162.64, 352.4, -455.69, 324.09, -97.708),
    5: (1.2885, 0.017309, -0.088716, 1.1579, -8.073, 30.433, -68.162, 90.124, -65.162, 19.905),
    6: (9.9942, -0.083633, -0.34914, 2.7085, -11.565, 29.413, -46.009, 43.36, -22.586, 4.9953),
    7: (-85.334, -0.43967, 1.5139, -6.2625, 16.569, -28.921, 33.287, -24.312, 10.204, -1.8655),
    8: (-99.124, -0.21878, 0.88396, -3.1977, 6.8844, -9.4182, 8.3598, -4.6622, 1.48, -0.20284),
    9: (112.89, -0.26874, 0.98509, -2.0271, 2.6134, -2.1719, 1.1694, -0.39587, 0.076675, -0.0065042),
    10: (-0.90813, -0.041695, 0.29233, -0.60902, 0.74883, -0.58633, 0.29407, -0.089843, 0.015042, -0.0010513),
    11: (0.39991, 0.02076, -0.063737, -0.031258, 0.053016, -0.022349, 0.00091108, 0.0017567, -0.00044696, 3.3308e-05),
    12: (-2.1687, 0.024303, -0.15348, 0.11886, -0.05279, 0.014809, -0.0026543, 0.00029562, -1.8578e-05, 4.9754e-07),
    13: (-10.597, -0.12963, -0.055949, 0.068249, -0.025, 0.0047991, -0.00051807, 2.9364e-05, -6.2516e-07, -4.5705e-09),
    14: (-4.1672, -0.125, 0.035754, -0.0023591, -0.0016564, 0.00062914, -0.00010897, 1.0429e-05, -5.2871e-07, 1.1072e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.646, None),  # 1
    (8.165, 0.29, 1.5346),
    (2.622, 0.356, None),
    (0.0, 0.104, None),  # 4: stop
    (3.255, 0.86, 1.5444),  # 5
    (-3.801, 0.315, None),
    (5.705, 0.262, 1.67),
    (3.114, 0.196, None),
    (177.161, 1.08, 1.5444),
    (-1.446, 0.119, None),  # 10
    (3.672, 0.34, 1.67),
    (2.031, 0.539, None),
    (1.539, 0.42, 1.5444),
    (0.921, 0.5, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.487, None),  # 16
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
lens = build(ROWS, angle=54.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
