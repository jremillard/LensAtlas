"""Zoom lens, 18 elements, 24.72 to 194.043 mm, f/4.12 to 6.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # entrance pupil diameter, d5, d14, d17, d25, d28, d32
    1: (6.00007, 1.56355, 18.90672, 10.22026, 6.4992, 10.45535, 9.29026),
    2: (10.0, 16.96393, 9.7796, 5.92276, 5.70254, 15.5495, 19.244964),
    3: (17.9188, 42.92481, 3.82294, 2.94135, 5.42574, 18.80771, 28.464161),
    4: (29.8526, 58.95782, 0.5, 1.2, 2.5, 23.4748, 34.527042),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.9193, 5.26888e-06, -1.61582e-08, 5.3791e-11, -9.15512e-14),
    14: (5.0, 8.64764e-07, -1.04249e-08, -8.45595e-12, 4.36832e-13),
    16: (-1.0411, -5.82687e-06, 1.89727e-08, -3.04157e-10, 1.94188e-12),
    25: (0.0633, 1.55522e-05, -4.60661e-08, 2.01166e-10, -8.69226e-13),
    28: (-1.0, -8.62706e-06, 9.53672e-08, -5.21848e-10, 1.74761e-12),
}  # fmt: skip


def rows(d5, d14, d17, d25, d28, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (151.3952, 2.0, 1.84666),  # 1
        (87.2806, 5.928, 1.59319),
        (-1349.859, 0.1, None),
        (76.7487, 4.4238, 1.59319),
        (320.357, d5, None),  # 5
        (395.1403, 1.25, 1.883),
        (17.9444, 4.0881, None),
        (172.0131, 1.0, 1.944421),
        (41.2622, 0.6317, None),
        (28.091, 3.7608, 1.92286),  # 10
        (282.0417, 1.6588, None),
        (-43.9082, 1.6452, 1.78472),
        (-19.4929, 1.1, 1.839318),
        (-367.313, d14, None),
        (0.0, 1.823, None),  # 15
        (25.2025, 2.7754, 1.609605),
        (116.8971, d17, None),
        (27.7315, 3.2255, 1.59319),
        (-829.3049, 0.7234, None),
        (31.9256, 2.0849, 1.953747),  # 20
        (14.4283, 4.6386, 1.48749),
        (87.2035, 0.773, None),
        (61.3969, 5.242, 1.49782),
        (-18.0219, 4.1197, 1.882023),
        (-25.6911, d25, None),  # 25
        (-1678.9249, 3.0141, 1.902),
        (-33.6869, 1.0, 1.85108),
        (40.9152, d28, None),
        (-15.445, 1.25, 1.816),
        (-29.1017, 0.1, None),  # 30
        (-162.7939, 2.9649, 1.95),
        (-61.0034, d32, None),  # 32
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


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
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=41.9483)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
