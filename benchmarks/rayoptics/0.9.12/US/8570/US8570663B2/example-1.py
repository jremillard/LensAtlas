"""US8570663B2/example-1: zoom lens, 12 elements, 4.52 to 138.07 mm, f/1.44 to 4.8. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d19, d22
    1: (4.52, 1.44, 33.59, 0.6, 25.37, 11.3, 10.48),
    2: (59.42, 4.46, 2.89, 22.08, 3.89, 6.29, 15.49),
    3: (88.05, 4.7, 1.95, 23.75, 2.22, 12.14, 9.64),
    4: (138.07, 4.8, 1.24, 24.47, 1.5, 19.89, 1.89),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-0.995646, 1.34143e-05, 2.06063e-07, 8.17179e-10, -1.21846e-12),
    17: (-10.8223, 6.08106e-05, -1.26736e-07, 0.0, 0.0),
    20: (1.39372, -7.59345e-05, -6.22784e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d14, d19, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.688, 1.2, (2.001, 29.1)),  # 1
        (28.337, 6.32, (1.497, 81.5)),
        (261.194, 0.15, None),
        (29.732, 4.21, (1.497, 81.5)),
        (160.454, 0.15, None),  # 5
        (28.3, 2.47, (1.62299, 58.2)),
        (63.611, d7, None),
        (32.706, 0.5, (2.001, 29.1)),
        (5.453, 3.0, None),
        (-23.309, 0.5, (2.001, 29.1)),  # 10
        (24.249, 0.15, None),
        (12.28, 2.26, (1.92286, 18.9)),
        (-14.89, 0.5, (1.883, 40.8)),
        (71.077, d14, None),
        (0.0, 1.4, None),  # 15: stop
        (10.517, 4.9, (1.6935, 53.2)),
        (-30.407, 0.15, None),
        (24.415, 0.7, (2.001, 29.1)),
        (9.792, d19, None),
        (16.627, 3.25, (1.55332, 71.7)),  # 20
        (-12.131, 0.5, (1.94595, 18)),
        (-17.148, d22, None),
        (0.0, 3.0, (1.51633, 64.1)),
        (0.0, 1.0, None),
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
