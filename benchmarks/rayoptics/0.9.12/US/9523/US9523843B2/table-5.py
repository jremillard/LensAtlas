"""US9523843B2/table-5: zoom lens, 19 elements, 18.54 to 290.992 mm, f/4.11 to 5.4. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d28, d33
    1: (18.53979, 4.10702, 38.99845, 2.15153, 40.45482, 8.84506, 39.116914),
    2: (104.99746, 5.39973, None, 45.02627, 13.14016, 1.9942, 89.390474),
    3: (290.99204, 5.39939, None, 65.69297, 2.0, 1.5, 99.166424),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-6.7774, 6.7998e-06, -2.5273e-08, 8.2615e-11, -1.0286e-13),
    24: (1.8196, 4.5975e-06, 4.2835e-09, 0.0, 0.0),
    29: (-7.5363, -1.9531e-05, 1.7905e-08, -1.5507e-10, 4.1377e-13),
}  # fmt: skip


def rows(d5, d15, d28, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (123.95945, 2.0, (1.85026, 32.35)),  # 1
        (65.81889, 9.3, (1.49782, 82.52)),
        (-679.81898, 0.1, None),
        (66.63494, 6.2, (1.59319, 67.87)),
        (419.93083, d5, None),  # 5
        (162.32416, 0.15, (1.55389, 38.09)),
        (146.07537, 1.0, (1.834807, 42.72)),
        (16.13035, 6.55, None),
        (-35.27597, 1.0, (1.882997, 40.76)),
        (60.44503, 0.1, None),  # 10
        (37.37226, 5.2, (1.84666, 23.78)),
        (-32.72792, 0.82143, None),
        (-23.94628, 1.0, (1.882997, 40.76)),
        (-252.41497, 2.0, (1.80809, 22.79)),
        (-72.44788, d15, None),  # 15
        (0.0, 1.0, None),  # 16: stop
        (36.72216, 3.3, (1.59319, 67.87)),
        (-118.19629, 0.1, None),
        (41.37679, 3.15, (1.48749, 70.41)),
        (-92.34292, 0.1, None),  # 20
        (42.34033, 3.8, (1.48749, 70.41)),
        (-41.00357, 1.0, (1.805181, 25.43)),
        (259.36092, 3.81909, None),
        (-63.64853, 1.0, (1.8061, 40.94)),
        (22.0, 2.9, (1.805181, 25.43)),  # 25
        (150.57815, 4.2, None),
        (-45.82441, 1.0, (1.882997, 40.76)),
        (-215.98952, d28, None),
        (77.17936, 3.15, (1.58913, 61.16)),
        (-37.11866, 0.1, None),  # 30
        (-261.29488, 1.0, (1.882997, 40.76)),
        (39.98076, 4.4, (1.518229, 58.93)),
        (-48.52092, d33, None),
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
