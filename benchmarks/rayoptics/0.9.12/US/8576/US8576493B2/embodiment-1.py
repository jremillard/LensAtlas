"""US8576493B2/embodiment-1: zoom lens, 8 elements, 14.399 to 40.319 mm, f/3.61 to 5.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d6, d16
    1: (14.3987, 3.60517, 40.071, 6.5172, 27.5753, 29.099285),
    2: (24.0939, 4.7002, None, 7.1216, 11.4836, 39.82691),
    3: (40.3185, 5.76812, None, 6.7444, 2.1, 57.557364),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -2.2869e-05, -8.21557e-08, -3.65299e-10, -1.97419e-12),
    4: (0.0, -6.82611e-06, -5.54081e-08, 6.42339e-10, -4.30705e-12),
    6: (0.0, -1.11598e-05, 1.17977e-07, -1.73302e-09, 1.59732e-11),
    8: (0.0, -8.23363e-05, -1.23544e-06, -1.87392e-08, -4.33067e-10),
    9: (0.0, 2.93472e-05, -7.23152e-07, -3.72748e-08, -2.8725e-11),
}  # fmt: skip


def rows(d4, d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (104.7936, 1.7, (1.75039, 45.5)),  # 1
        (14.1196, 7.2393, None),
        (53.487, 4.2089, (1.63185, 23.4)),
        (-64.3231, d4, None),
        (-20.7467, 1.0, (1.5436, 56)),  # 5
        (-70.8506, d6, None),
        (0.0, 1.5, None),  # 7: stop
        (17.1862, 2.4704, (1.6082, 57.8)),
        (104.7887, 0.2, None),
        (26.6737, 0.8, (1.72342, 38)),  # 10
        (12.1625, 4.9693, (1.62041, 60.3)),
        (-16.6209, 0.2, None),
        (-242.0089, 0.8184, (1.70154, 41.1)),
        (11.9532, 4.2926, None),
        (41.5832, 1.7643, (1.5168, 64.2)),  # 15
        (-346.6783, d16, None),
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
