"""US8736973B2/example-7: zoom lens, 7 elements, 6.14 to 23.55 mm, f/2.06 to 5.17. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d14, d16
    1: (6.14, 2.06, 33.55, 18.8, 2.24, 4.53),
    2: (14.83, 3.61, 17.32, 4.9, 12.22, 4.49),
    3: (23.55, 5.17, 11.11, 1.27, 22.19, 4.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -4.49743e-05, 1.06216e-06, -2.61882e-09, -3.48695e-11),
    2: (-2.58403, 6.32275e-04, -7.76044e-06, 1.78744e-07, -1.6028e-09),
    7: (-0.367173, -1.15919e-04, -5.75992e-07, -1.82951e-08, -3.70363e-10),
    8: (867.739, 4.71782e-06, 8.54371e-07, -1.48366e-08, -8.11189e-10),
    12: (0.629157, 1.10227e-05, 2.12241e-06, -5.60447e-07, 5.27399e-08),
    13: (453.415, 1.54792e-05, 3.90558e-07, -6.51412e-07, 5.9784e-08),
}  # fmt: skip


def rows(d4, d14, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-7238.032, 1.3, (1.84954, 40.1)),  # 1
        (7.004, 2.38, None),
        (12.664, 2.05, (1.92286, 18.9)),
        (28.452, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (0.0, 0.2, None),
        (7.272, 2.7, (1.76414, 49)),
        (307.763, 0.2, None),
        (8.423, 1.6, (1.883, 40.8)),
        (8.552, 0.4, (2.14352, 17.8)),  # 10
        (4.75, 3.15, None),
        (20.559, 1.6, (1.883, 40.8)),
        (405.354, 0.6, None),
        (0.0, d14, None),
        (20.352, 1.8, (1.60311, 60.6)),  # 15
        (3086.124, d16, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 0.72, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
