"""Zoom lens, 10 elements, 4.79972 to 33.5956 mm, f/3.2067 to 5.98. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d3, d8, d14, d16
    1: (1.49678, 0.4, 8.32803, 2.60046, 3.45059),
    2: (2.78604, 6.20872, 3.73374, 7.3899, 3.31498),
    3: (5.61799, 11.9032, 0.7, 13.6333, 1.49666),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -7.0207e-05, 7.8263e-07, -1.5101e-09, 0.0),
    2: (0.0, -0.00012751, 1.8248e-06, -2.47e-08, 0.0),
    3: (0.0, -9.5712e-05, 2.7897e-06, -2.933e-08, 1.4761e-10),
    6: (33.6183, -0.00088519, -1.5697e-05, -7.0488e-06, 1.0529e-07),
    7: (0.0, 0.00061028, -0.00014572, 0.0, 0.0),
    8: (0.0, -0.0018064, -1.7011e-05, -2.3073e-06, 0.0),
    10: (0.0245, -0.0033011, -6.8213e-05, -3.7016e-05, -4.0001e-06),
    11: (-6.1187, -0.0036262, 8.0005e-05, -5.3596e-05, 0.0),
    17: (0.0, -0.00092442, 1.2952e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (12.7761, 0.1, 1.63387),  # 1
        (9.2401, 3.3169, 1.62263),
        (49.7298, d3, None),
        (49.4281, 0.7, 1.883),
        (3.9335, 1.9, None),  # 5
        (-25.4911, 1.0, 1.63387),
        (-4.7845, 0.8, 1.62263),
        (-26.5242, d8, None),
        (0.0, -0.3, None),
        (5.7804, 1.8206, 1.58313),  # 10
        (-6.4315, 0.1, None),
        (8.0856, 1.5967, 1.6968),
        (-9.5283, 0.3, 1.69895),
        (3.4589, d14, None),
        (-15.2732, 1.5, 1.53071),  # 15
        (-8.4318, d16, None),
        (17.7722, 1.2, 1.53071),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5515, None),  # 20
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
lens = build(table, epd=epd, angle=42.7)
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
