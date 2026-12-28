"""US8018660B2/example-2: zoom lens, 11 elements, 4.42 to 52.51 mm, f/2 to 3.2. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d21
    1: (4.42, 2.0, 26.96, 0.7, 16.94, 4.29, 6.45),
    2: (21.36, 2.76, 6.01, 15.25, 5.97, 2.12, 8.63),
    3: (52.51, 3.2, 2.45, 19.45, 2.63, 6.85, 3.9),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.241274, -3.87279e-04, -2.78067e-06, -1.05141e-07),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (39.416, 1.0, (1.84666, 23.8)),  # 1
        (20.944, 4.18, (1.60311, 60.6)),
        (-9330.579, 0.18, None),
        (20.158, 2.83, (1.713, 53.9)),
        (57.829, d5, None),  # 5
        (38.906, 0.6, (1.883, 40.8)),
        (4.766, 2.15, None),
        (-18.473, 0.5, (1.86254, 41.4)),
        (16.399, 0.41, None),
        (10.453, 1.62, (1.92286, 18.9)),  # 10
        (215.693, d11, None),
        (7.572, 2.3, (1.58313, 59.4)),
        (-45.145, 1.0, None),
        (0.0, 1.7, None),  # 14: stop
        (23.972, 0.5, (1.84666, 23.8)),  # 15
        (7.244, 0.8, None),
        (25.104, 1.3, (1.48749, 70.2)),
        (-24.604, d18, None),
        (11.22, 1.65, (1.883, 40.8)),
        (-31.419, 0.45, (2.14352, 17.8)),  # 20
        (-2058.495, d21, None),
        (0.0, 1.5, (1.544, 60)),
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
