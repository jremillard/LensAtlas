"""US7835089B2/example-3: zoom lens, 12 elements, 5.152 to 24.236 mm, f/4.12 to 6.04. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d11, d17, d20, d23, d27
    1: (5.15199, 4.11749, 40.18289, 0.5, 9.08002, 8.82371, 1.0, 6.11626, 0.599662),
    2: (10.14959, 4.50702, None, 5.23786, 4.34217, 5.68099, 2.18397, 8.07499, 0.599213),
    3: (24.2364, 6.03932, None, 8.98004, 0.59999, 1.0, 2.55813, 12.38184, 0.597914),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -7.8478e-05, -3.9707e-07, 2.6125e-09),
    6: (0.0, 2.8424e-05, -1.6747e-07, 2.8003e-09),
    8: (0.0, -4.7218e-04, -1.4168e-06, -1.8345e-07),
    14: (0.0, 7.1602e-05, -2.5089e-07, 0.0),
    18: (3.2637, -2.7225e-04, 1.5896e-06, 0.0),
}  # fmt: skip


def rows(d6, d11, d17, d20, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (27.2773, 0.7, (1.92286, 20.88)),  # 1
        (8.9548, 2.68, None),
        (0.0, 8.4, (1.84666, 23.78)),
        (0.0, 0.2, None),
        (13.6668, 2.55, (1.6935, 53.22)),  # 5
        (-17.227, d6, None),
        (-32.5, 0.7, (1.755121, 45.6)),
        (6.2845, 0.97, None),
        (-17.7842, 0.4, (1.882997, 40.76)),
        (7.5992, 1.8, (1.92286, 20.88)),  # 10
        (-52.9614, d11, None),
        (0.0, 0.3, None),  # 12: stop
        (8.7381, 1.3, (1.6935, 53.22)),
        (-29.8645, 0.1, None),
        (7.2172, 1.55, (1.518229, 58.93)),  # 15
        (-12.4753, 0.4, (1.882997, 40.76)),
        (7.9213, d17, None),
        (14.2955, 3.45, (1.6935, 53.22)),
        (-5.5249, 0.65, (1.903658, 31.31)),
        (-10.9042, d20, None),  # 20
        (17.7272, 2.6, (1.603001, 65.44)),
        (-7.1407, 0.4, (1.834, 37.16)),
        (16.1148, d23, None),
        (0.0, 0.21, (1.51633, 64.14)),
        (0.0, 1.0, None),  # 25
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, d27, None),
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
