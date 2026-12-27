"""US10606047B2/example-6: zoom lens, 17 elements, 16.4 to 34 mm, f/2.83 to 2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d8, d15, d23, d31
    1: (16.4, 2.83, 53.7, 25.331, 3.0, 11.785, 26.814),
    2: (23.5, 2.84, None, 11.804, 11.367, 6.392, 33.896),
    3: (34.0, 2.9, None, 2.0, 14.56, 1.2, 48.769),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 7.98258e-07, 1.75025e-09, -7.04385e-12, 6.72581e-15),
    2: (-1.0, 6.66652e-06, 7.09047e-10, 7.3349e-11, -2.47224e-13),
    3: (0.0, -4.11933e-06, -1.72136e-09, 1.46976e-11, -1.21272e-13),
    23: (0.0, -1.67444e-06, -3.26939e-09, 3.01005e-11, -7.44169e-14),
    31: (0.0, 9.56902e-06, -6.32519e-09, 1.023e-11, -1.47998e-13),
}  # fmt: skip


def rows(d8, d15, d23, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (137.45565, 3.0, (1.7669, 46.9)),  # 1
        (16.7164, 13.249, None),
        (-200.0, 1.8, (1.7669, 46.9)),
        (140.79042, 2.774, None),
        (-91.00641, 1.7, (1.49782, 82.6)),  # 5
        (130.91139, 1.2, None),
        (57.71328, 4.309, (1.7552, 27.6)),
        (-391.1842, d8, None),
        (57.45469, 3.759, (1.57957, 53.7)),
        (-136.0462, 0.1, None),  # 10
        (63.50444, 1.4, (1.84666, 23.8)),
        (22.40727, 4.835, (1.60342, 38)),
        (125.90248, 5.722, None),
        (62.3021, 4.178, (1.49782, 82.6)),
        (-89.5904, d15, None),  # 15
        (0.0, 3.263, None),  # 16: stop
        (-44.41333, 1.0, (1.804, 46.6)),
        (364.43292, 0.1, None),
        (88.64581, 3.07, (1.84666, 23.8)),
        (-128.41166, 2.0, None),  # 20
        (-105.41745, 1.0, (1.804, 46.6)),
        (31.4715, 3.668, (1.80518, 25.4)),
        (117.62838, d23, None),
        (32.8051, 9.246, (1.49782, 82.6)),
        (-24.51709, 1.5, (1.8044, 39.6)),  # 25
        (-41.14254, 0.1, None),
        (29.14204, 1.5, (1.801, 34.9)),
        (16.11298, 14.456, (1.49782, 82.6)),
        (-33.6199, 1.759, None),
        (-29.20249, 2.0, (1.80604, 40.7)),  # 30
        (-200.0, d31, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
