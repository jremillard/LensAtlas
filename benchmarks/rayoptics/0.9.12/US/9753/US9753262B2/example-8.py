"""US9753262B2/example-8: zoom lens, 15 elements, 12.84 to 60.72 mm, f/2.06 to 4. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d16, d21, d23, d27, d29
    1: (12.84, 2.06, 35.53, 0.97, 22.7, 1.79, 1.0, 1.6, 4.51, 2.43),
    2: (22.9, 3.5, 24.55, 7.15, 10.6, 2.24, 1.54, 3.01, 4.62, 7.31),
    3: (60.72, 4.0, 10.5, 20.08, 0.37, 1.49, 4.01, 4.89, 15.16, 8.21),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.373281, -2.87469e-05, -1.43879e-09, 0.0),
    12: (0.0, -7.10544e-06, 7.21597e-08, 0.0),
    17: (0.0, 5.01704e-06, 5.36124e-07, 9.06625e-09),
    18: (0.0, 5.86535e-05, 7.68295e-07, 1.04881e-08),
    26: (0.0, 2.29362e-05, 1.01746e-06, -1.39431e-08),
    27: (0.0, 5.25145e-05, 5.24511e-07, -8.63217e-09),
}  # fmt: skip


def rows(d3, d9, d16, d21, d23, d27, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.934, 1.1, (1.92286, 18.9)),  # 1
        (32.95, 4.75, (1.7725, 49.6)),
        (580.069, d3, None),
        (-513.829, 0.75, (1.91082, 35.3)),
        (13.265, 5.83, None),  # 5
        (-29.292, 0.62, (1.713, 53.9)),
        (64.06, 0.06, None),
        (38.538, 2.2, (1.95906, 17.5)),
        (-161.691, d9, None),
        (0.0, -0.1, None),  # 10
        (19.565, 3.4, (1.76802, 49.2)),
        (-158.134, 0.1, None),
        (11.551, 3.15, (1.48749, 70.2)),
        (19.661, 0.55, (2.00069, 25.5)),
        (10.935, 5.29, None),  # 15
        (0.0, d16, None),  # 16: stop
        (16.975, 2.1, (1.6935, 53.2)),
        (137.85, 0.89, None),
        (-172.312, 0.65, (1.8165, 24.2)),
        (45.566, 3.05, (1.48749, 70.2)),  # 20
        (-17.026, d21, None),
        (-23.91, 0.5, (1.65503, 31)),
        (-60.232, d23, None),
        (145.122, 1.41, (1.97421, 19.8)),
        (518.995, 1.13, None),  # 25
        (-24.712, 0.7, (1.85135, 40.1)),
        (75.92, d27, None),
        (26.187, 3.5, (1.91082, 35.3)),
        (200.0, d29, None),
        (0.0, 1.55, (1.51633, 64.1)),  # 30
        (0.0, 3.31, None),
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
