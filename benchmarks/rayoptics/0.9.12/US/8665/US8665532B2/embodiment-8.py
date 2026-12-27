"""US8665532B2/embodiment-8: zoom lens, 10 elements, 5.549 to 37.08 mm, f/3.41 to 6.41. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d17, d19, d21
    1: (5.5488, 3.40608, 37.3716, 0.33, 10.7483, 5.4943, 4.1884, 0.491272),
    2: (14.3188, 4.8413, None, 5.9905, 5.068, 12.5376, 3.2396, 0.45433),
    3: (37.08, 6.4118, None, 11.5402, 0.89, 19.3851, 2.5778, 0.460966),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, 1.45707e-05, -7.0414e-08, 1.09527e-08, -4.93604e-10, 8.96549e-12, -5.91168e-14),
    6: (0.0, -2.15651e-04, -2.09617e-05, 2.17302e-06, 6.08565e-09, -1.54598e-08, 7.0004e-10),
    14: (0.0, -3.13441e-03, -1.14529e-04, -2.39648e-06, -2.4994e-07, 0.0, 0.0),
    18: (0.0, 4.31871e-04, 1.23307e-05, -2.3629e-06, 6.25471e-08, 0.0, 0.0),
    19: (0.0, 7.27222e-04, -1.13146e-05, -2.24735e-06, 7.23141e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (15.5542, 0.65, (1.84666, 23.8)),  # 1
        (11.4698, 0.01, (1.56732, 42.8)),
        (11.4698, 3.3555, (1.58332, 59.1)),
        (-163.3277, d4, None),
        (-236.2939, 0.3, (1.52996, 55.8)),  # 5
        (4.5774, 2.8117, None),
        (-12.2261, 0.3, (1.816, 46.6)),
        (16.8916, 0.4947, None),
        (12.5707, 0.8451, (1.92286, 20.9)),
        (0.0, d10, None),  # 10
        (0.0, 0.3, None),  # 11: stop
        (4.3667, 1.9024, (1.497, 81.6)),
        (-249.2922, 0.1, None),
        (7.9073, 1.2134, (1.52996, 55.8)),
        (-9.4461, 0.1, None),  # 15
        (-32.4283, 0.4, (1.58387, 30.9)),
        (3.9884, d17, None),
        (19.9185, 1.3776, (1.52996, 55.8)),
        (-28.6646, d19, None),
        (0.0, 0.78, (1.5168, 64.2)),  # 20
        (0.0, d21, None),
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
