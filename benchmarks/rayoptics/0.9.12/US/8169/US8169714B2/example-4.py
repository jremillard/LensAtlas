"""US8169714B2/example-4: zoom lens, 11 elements, 11.22 to 21.56 mm, f/4.08 to 5.77. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d20
    1: (11.22, 4.08, 46.7, 19.666, 22.091),
    2: (21.56, 5.77, 26.95, 2.232, 36.962),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (563.78, 5.709e-05, -3.634e-07, 1.208e-09, -1.767e-12, 0.0),
    2: (-0.435, -4.103e-05, 7.551e-08, -1.168e-08, 3.84e-11, -3.73e-13),
    4: (0.0, 8.548e-05, 3.413e-07, -1.992e-10, 4.11e-11, 0.0),
    19: (0.0, -7.166e-05, 3.633e-07, -2.984e-09, 2.245e-11, 0.0),
    20: (-0.779, -1.003e-05, -1.344e-07, 2.677e-09, -1.595e-11, 0.0),
}  # fmt: skip


def rows(d6, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (338.104, 2.5, (1.8061, 40.92)),  # 1
        (9.461, 6.184, None),
        (-28.653, 1.9, (1.5831, 59.38)),
        (189.462, 1.0, None),
        (21.356, 3.192, (1.8052, 25.42)),  # 5
        (198.383, d6, None),
        (379.117, 1.94, (1.5532, 52.41)),
        (-37.974, 3.35, None),
        (0.0, 1.0, None),  # 9: stop
        (15.17, 2.291, (1.7863, 41.57)),  # 10
        (378.434, 0.2, None),
        (147.91, 3.435, (1.4875, 70.23)),
        (-32.72, 0.9, (1.9037, 31.32)),
        (14.723, 5.985, (1.497, 81.54)),
        (-23.347, 0.2, None),  # 15
        (-204.418, 3.726, (1.6129, 37)),
        (-9.998, 1.1, (1.883, 40.76)),
        (20.819, 0.486, None),
        (19.506, 5.2, (1.5825, 59.32)),
        (-15.903, d20, None),  # 20
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
