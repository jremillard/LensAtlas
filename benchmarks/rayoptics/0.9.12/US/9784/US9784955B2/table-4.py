"""Zoom lens, 10 elements, 3.11 to 29.81 mm, f/1.65 to 4.5. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d2, d9, d17, d19, d21
    1: (1.88485, 0.5, 52.05, 1.66, 1.46, 3.78414),
    2: (5.07463, 28.31, 11.39, 2.44, 13.52, 3.78879),
    3: (6.62444, 17.24, 1.5, 6.2, 30.73, 3.72949),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-0.642118, -1.70544e-05, 2.6457e-08, -2.14831e-10),
    12: (1.53747, 3.78429e-05, -1.04281e-08, -5.92943e-10),
    18: (5.52229, -0.000334129, -1.84867e-10, 1.71488e-07),
    19: (-17.0338, -0.000206412, 1.9352e-07, 1.9892e-07),
}  # fmt: skip


def rows(d2, d9, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (49.555, 4.37, 1.6968),  # 1
        (78.726, d2, None),
        (39.833, 1.3, 1.91082),
        (14.149, 4.33, None),
        (20.407, 0.9, 1.7725),  # 5
        (11.996, 7.06, None),
        (-55.904, 0.7, 1.83481),
        (16.432, 3.22, 1.95906),
        (64.489, d9, None),
        (0.0, 1.03, None),  # 10
        (11.954, 3.67, 1.4971),
        (-38.954, 2.86, None),
        (9.341, 2.43, 1.497),
        (19.834, 0.45, 2.001),
        (8.332, 4.05, None),  # 15
        (13.395, 6.02, 1.59522),
        (-27.183, d17, None),
        (-36.005, 0.67, 1.55332),
        (47.326, d19, None),
        (0.0, 1.44, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
lens = build(table, epd=epd, angle=14.3)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, angle=6.51)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
