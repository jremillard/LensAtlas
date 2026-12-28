"""US8902510B2/table-33: zoom lens, 10 elements, 5.14 to 14.81 mm, f/2.8 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d9, d19, d23
    1: (5.14, 2.8, 45.7, 22.329, 9.127, 0.528796),
    2: (10.0, 3.6, 25.3, 7.129, 14.721, 0.528906),
    3: (14.81, 4.5, 17.5, 1.913, 20.252, 0.528518),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -7.476e-05, -1.42e-07, -5.522e-09),
    13: (0.0, -2.224e-04, -8.78e-06, 0.0),
    14: (0.0, -1.259e-04, -1.301e-05, 1.531e-07),
    18: (0.0, 3.293e-04, -1.557e-06, 0.0),
    19: (0.0, 5.54e-04, 1.037e-05, 0.0),
}  # fmt: skip


def rows(d9, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.013, 1.637, (1.7725, 49.6)),  # 1
        (14.571, 0.2, (1.52972, 42.7)),
        (11.842, 1.683, None),
        (19.641, 1.2, (1.8042, 46.5)),
        (9.766, 2.985, None),  # 5
        (118.199, 1.2, (1.7725, 49.6)),
        (11.391, 3.494, None),
        (17.332, 2.489, (1.84666, 23.8)),
        (62.012, d9, None),
        (0.0, 1.0, None),  # 10: stop
        (8.814, 1.943, (1.48749, 70.4)),
        (110.518, 0.5, None),
        (19.869, 1.6, (1.497, 81.6)),
        (-135.131, 0.292, None),
        (14.345, 2.602, (1.497, 81.6)),  # 15
        (-11.35, 3.048, (1.8061, 40.7)),
        (7.191, 0.312, None),
        (8.878, 2.224, (1.55332, 71.7)),
        (-20.499, d19, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 20
        (0.0, 0.62, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, d23, None),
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
