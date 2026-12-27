"""US12222478B2/example-4: zoom lens, 12 elements, 14.42 to 29.1 mm, f/4.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d8, d14, d19, d21, d23
    1: (14.42, 4.073, 57.894, 33.229, 2.125, 2.0, 8.5, 14.998309),
    2: (20.0, 4.072, None, 16.105, 2.115, 2.982, 5.069, 23.092549),
    3: (29.1, 4.066, None, 1.5, 2.279, 4.774, 3.922, 30.399423),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, -9.16e-07, 3e-08, -1.16e-10, 1.53e-13, 0.0),
    4: (-1.0, 3.15e-05, -2.15e-08, 4.46e-10, -1.1e-12, 2.22e-15),
    17: (0.0, 5.91e-05, 1.04e-07, 3.02e-09, -4.09e-11, 0.0),
    23: (0.0, 3.06e-05, 2.73e-08, -4.72e-11, 7.08e-13, 0.0),
}  # fmt: skip


def rows(d8, d14, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (92.6299, 3.0, (1.68348, 54.8)),  # 1
        (15.6707, 4.579, None),
        (28.3714, 2.9, (1.68348, 54.8)),
        (21.1217, 12.704, None),
        (-37.5549, 1.9, (1.68348, 54.8)),  # 5
        (88.7538, 0.1, None),
        (98.4709, 5.412, (1.86109, 34.82)),
        (-53.5809, d8, None),
        (20.4942, 4.232, (1.59349, 67)),
        (164.2419, 3.859, None),  # 10
        (16.6996, 1.2, (1.883, 40.66)),
        (8.6895, 4.536, (1.52748, 56)),
        (180.5156, 2.5, None),
        (0.0, d14, None),  # 14: stop
        (-357.3526, 1.1, (1.816, 46.59)),  # 15
        (14.5973, 3.507, (1.49782, 82.57)),
        (-561.4574, 1.192, None),
        (36.9758, 6.029, (1.49782, 82.57)),
        (-12.8551, d19, None),
        (-20.0563, 1.0, (1.55199, 62.6)),  # 20
        (48.7452, d21, None),
        (-64.1291, 1.2, (1.5168, 63.88)),
        (-53.1851, d23, None),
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
