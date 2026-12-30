"""Zoom lens, 10 elements, 5.04097 to 48.54712 mm, f/3.2977 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # entrance pupil diameter, d4, d9, d15, d17
    1: (1.52863, 0.3, 15.15013, 2.13292, 4.82418),
    2: (3.01443, 9.30126, 8.09116, 11.82711, 3.68351),
    3: (8.09119, 18.91884, 1.62894, 15.42319, 3.09856),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.0016, 4.2901e-05, 1.2508e-07, -1.9714e-09, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 1.6095e-05, 3.206e-08, -3.4634e-10, 9.7277e-13, -1.459e-14, 0.0, 0.0),
    5: (0.0, -0.00013849, -1.3476e-07, 1.5487e-08, -1.411e-10, 0.0, 0.0, 0.0),
    6: (0.0, 7.6298e-05, 2.9686e-06, 1.1996e-07, -1.8781e-08, 0.0, 0.0, 0.0),
    9: (0.0, -0.00038339, -6.5852e-06, 4.9468e-07, -1.1383e-08, 1.872e-10, 0.0, 0.0),
    11: (0.0, -0.00042168, 0.00028782, -0.00010758, 2.0092e-05, -1.2693e-06, 0.0, 0.0),
    12: (0.0, 0.0014382, 0.00057157, -0.00025981, 6.2688e-05, -5.0861e-06, 0.0, 0.0),
    16: (0.0, -5.1496e-05, 2.3163e-06, 0.0, 0.0, 2.6933e-10, 0.0, 0.0),
    17: (0.0, 0.0, 0.0, 0.0, 5.8498e-09, 0.0, 0.0, 2.016e-13),
}  # fmt: skip


def rows(d4, d9, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (32.5925, 4.0, 1.72916),  # 1
        (-30.601, 0.2, 1.5254),
        (-28.7172, 0.1, 1.63387),
        (-177.0432, d4, None),
        (124.9393, 0.8, 1.85135),  # 5
        (6.5898, 2.7747, None),
        (-83.152, 1.7176, 1.94595),
        (-12.7647, 0.7, 1.7432),
        (54.0262, d9, None),
        (0.0, 0.0, None),  # 10
        (4.4837, 2.5441, 1.59201),
        (-30.7701, 0.101, None),
        (7.861, 1.428, 1.497),
        (-9.2372, 0.42, 1.62004),
        (3.4521, d15, None),  # 15
        (22.7893, 2.3677, 1.53071),
        (-13.6916, d17, None),
        (0.0, 0.4, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.3127, None),  # 21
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
lens = build(table, epd=epd, angle=39.7)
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
