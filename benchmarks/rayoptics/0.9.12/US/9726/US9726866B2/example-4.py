"""US9726866B2/example-4: zoom lens, 13 elements, 4.33 to 83.84 mm, f/1.85 to 2.88. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d7, d15, d16, d22, d25, d27
    1: (4.33, 1.85, 32.43, 1.24, 32.11, 6.21, 12.52, 6.64, 0.999186),
    2: (37.32, 2.68, 4.22, 27.12, 6.23, 4.09, 6.98, 14.3, 0.993865),
    3: (83.84, 2.88, 1.88, 31.07, 2.28, 3.1, 12.41, 9.86, 0.990471),
}

ASPHERES = {  # surface: K, A4, A6
    17: (-0.395101, -7.22781e-06, -1.67185e-07),
    21: (-1.49619, -5.51867e-07, 7.68037e-07),
}  # fmt: skip


def rows(d7, d15, d16, d22, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (53.156, 1.29, (2.00069, 25.5)),  # 1
        (34.139, 4.62, (1.437, 95.1)),
        (-804.569, 0.17, None),
        (32.5, 3.35, (1.43875, 94.9)),
        (116.329, 0.17, None),  # 5
        (44.909, 1.82, (1.883, 40.8)),
        (89.988, d7, None),
        (120.894, 0.6, (1.95375, 32.3)),
        (7.651, 2.84, None),
        (63.868, 0.6, (1.83481, 42.7)),  # 10
        (26.578, 1.6, None),
        (-16.232, 0.6, (1.713, 53.9)),
        (25.881, 0.17, None),
        (20.245, 1.79, (2.103, 18.1)),
        (-100.309, d15, None),  # 15
        (0.0, d16, None),  # 16: stop
        (10.374, 3.64, (1.58313, 59.4)),
        (-73.078, 3.49, None),
        (-77.487, 0.6, (1.91082, 35.3)),
        (10.233, 0.46, None),  # 20
        (11.144, 2.64, (1.55332, 71.7)),
        (-25.87, d22, None),
        (16.078, 2.92, (1.59522, 67.7)),
        (-14.75, 0.6, (2.001, 29.1)),
        (-28.599, d25, None),  # 25
        (0.0, 1.97, (1.51633, 64.1)),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
