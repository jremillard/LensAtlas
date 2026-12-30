"""Zoom lens, 7 elements, 5.25 to 24.91 mm, f/1.86 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d13, d15
    1: (2.82258, 19.6486, 4.8443, 2.8508),
    2: (3.32857, 7.2725, 13.5334, 2.2801),
    3: (4.23639, 1.63, 30.1052, 2.0561),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.7382, 1.17435e-05, 1.31694e-06, -4.48411e-08, 3.76222e-10),
    3: (0.0, -5.84911e-05, -3.75428e-08, 4.84872e-10, 0.0),
    4: (0.0, -8.03957e-05, 0.0, 0.0, 0.0),
    6: (-0.5703, 0.0, 2.50421e-09, 0.0, 0.0),
    7: (0.0, 5.581669e-05, -5.00534e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-325.23, 0.7, 1.81),  # 1
        (6.4609, 3.6126, None),
        (14.8609, 1.55, 2.1478),
        (25.2256, d4, None),
        (0.0, 0.35, None),  # 5
        (7.9487, 2.55, 1.72903),
        (-103.5336, 0.1, None),
        (9.3639, 2.6, 1.7725),
        (-25.2879, 0.6, 2.001),
        (5.2126, 1.0513, None),  # 10
        (20.5, 1.9, 1.57957),
        (-23.149, 0.3, None),
        (0.0, d13, None),
        (24.8104, 2.0, 1.603),
        (-35.771, d15, None),  # 15
        (0.0, 0.4, 1.5168),
        (0.0, 0.3, None),
        (0.0, 0.5, 1.5168),
        (0.0, 0.53, None),  # 19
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
lens = build(table, epd=epd, angle=44.955)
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
