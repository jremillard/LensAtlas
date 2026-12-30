"""Zoom lens, 11 elements, 6.05548 to 29.95656 mm, f/3.5665 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # entrance pupil diameter, d6, d11, d14, d19, d21
    1: (1.69788, 0.50003, 9.1621, 9.52011, 2.07348, 4.38036),
    2: (2.92667, 5.88301, 3.8133, 6.11522, 5.14283, 4.71375),
    3: (5.07738, 8.94381, 0.71775, 1.30566, 12.98956, 1.6787),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0639, -5.2118e-05, -4.6746e-07, -7.3018e-09),
    6: (0.0542, 4.8939e-06, -4.5994e-07, -4.8537e-10),
    9: (-0.0576, -0.00024174, -9.7041e-06, 0.0),
    10: (-0.2467, -0.00048933, -2.2127e-05, 0.0),
    11: (-0.3437, -0.00016342, 2.6262e-08, 0.0),
    15: (-0.6088, -0.00011787, 9.9248e-06, -9.4305e-07),
    16: (-0.4441, -0.00010911, 7.9543e-06, -9.8771e-07),
    20: (0.052, -0.00011624, -2.3382e-06, -9.5638e-08),
}  # fmt: skip


def rows(d6, d11, d14, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (22.4929, 1.0, 2.14352),  # 1
        (11.8604, 2.8, None),
        (0.0, 10.8, 1.8061),
        (0.0, 0.2, None),
        (13.1837, 2.3, 1.7432),  # 5
        (-34.1727, d6, None),
        (-316.4678, 0.5, 1.83481),
        (9.5184, 1.3, None),
        (-16.5834, 0.5, 1.72916),
        (15.7202, 0.5, 1.73),  # 10
        (4390.5344, d11, None),
        (22.7499, 0.8, 1.51633),
        (-41.8739, 0.6, None),
        (0.0, d14, None),
        (11.0409, 2.5, 1.83481),  # 15
        (-87.1887, 0.15, None),
        (8.3163, 1.6, 1.6968),
        (-83.3582, 0.5, 2.00069),
        (6.5305, d19, None),
        (10.4612, 1.6, 1.5254),  # 20
        (-30.7284, d21, None),
        (-34.9221, 0.8, 1.63259),
        (8.382, 1.8, None),
        (0.0, 0.8, 1.51633),
        (0.0, 0.8013, None),  # 25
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
lens = build(table, epd=epd, angle=36.7)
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
print(json.dumps(out))
