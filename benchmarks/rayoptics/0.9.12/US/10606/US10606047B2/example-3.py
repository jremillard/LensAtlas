"""US10606047B2/example-3: zoom lens, 17 elements, 16.4 to 34 mm, f/2.83 to 2.87. RayOptics 0.9.12.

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
    1: (16.4, 2.83, 53.8, 29.641, 3.0, 12.88, 24.417),
    2: (23.95, 2.81, None, 12.756, 11.881, 6.82, 31.945),
    3: (34.0, 2.87, None, 2.0, 16.064, 1.2, 45.425),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.11419e-06, 2.52394e-10, -5.86932e-12, 7.15071e-15),
    2: (-1.0, 6.59539e-06, -1.62162e-09, 8.2864e-11, -2.56086e-13),
    3: (0.0, -3.78859e-06, -3.13736e-09, 3.84551e-11, -1.62364e-13),
    23: (0.0, -1.6807e-06, -2.5218e-09, 2.06388e-11, -4.27009e-14),
    31: (0.0, 1.51955e-05, 9.57967e-09, -1.60225e-13, -1.30459e-14),
}  # fmt: skip


def rows(d8, d15, d23, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (163.30041, 3.0, (1.7669, 46.9)),  # 1
        (16.7164, 11.632, None),
        (-200.0, 1.722, (1.7669, 46.9)),
        (119.78033, 3.168, None),
        (-79.22706, 1.7, (1.497, 81.7)),  # 5
        (124.4392, 1.2, None),
        (62.3996, 4.89, (1.7552, 27.6)),
        (-133.8642, d8, None),
        (48.51093, 4.118, (1.58313, 59.4)),
        (-176.87394, 0.1, None),  # 10
        (49.08121, 1.4, (1.84666, 23.8)),
        (19.98762, 4.835, (1.60342, 38)),
        (63.37128, 6.286, None),
        (52.68721, 4.196, (1.497, 81.7)),
        (-113.72899, d15, None),  # 15
        (0.0, 3.263, None),  # 16: stop
        (-41.35615, 1.0, (1.90265, 35.7)),
        (-2033.8438, 0.1, None),
        (95.41351, 3.529, (1.84666, 23.8)),
        (-68.05697, 2.0, None),  # 20
        (-115.66704, 1.0, (1.804, 46.6)),
        (41.08343, 2.888, (1.80518, 25.4)),
        (107.26614, d23, None),
        (33.80083, 7.404, (1.497, 81.7)),
        (-44.75974, 0.1, None),  # 25
        (42.35968, 8.006, (1.56883, 56)),
        (-28.0, 1.5, (1.90366, 31.3)),
        (37.91033, 0.5, None),
        (36.97974, 8.146, (1.7, 48.1)),
        (-29.64467, 2.0, (1.80604, 40.7)),  # 30
        (60381.932, d31, None),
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
