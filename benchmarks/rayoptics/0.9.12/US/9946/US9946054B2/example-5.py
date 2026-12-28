"""US9946054B2/example-5: zoom lens, 16 elements, 3.5 to 349.15 mm, f/3.3 to 7.33. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d7, d15, d16, d23, d26, d29
    1: (3.5, 3.3, 40.45, 0.65, 43.84, 4.48, 2.1, 3.72, 8.65),
    2: (34.95, 5.9, 6.33, 54.3, 4.31, 5.58, 11.38, 13.75, 15.31),
    3: (349.15, 7.33, 0.64, 79.57, 0.6, 0.49, 18.07, 28.35, 1.38),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (0.0, -6.91642e-05, -5.84855e-07, -4.40916e-09),
    18: (0.0, 7.44965e-05, -8.56635e-07, 6.78988e-10),
}  # fmt: skip


def rows(d7, d15, d16, d23, d26, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (110.99, 1.45, (1.91082, 35.3)),  # 1
        (68.442, 4.6, (1.43875, 94.9)),
        (278.649, 0.05, None),
        (95.063, 4.4, (1.43875, 94.9)),
        (-711.794, 0.05, None),  # 5
        (60.097, 4.4, (1.43875, 94.9)),
        (186.342, d7, None),
        (-334.745, 0.69, (1.83481, 42.7)),
        (9.091, 4.2, None),
        (-33.978, 0.55, (1.804, 46.6)),  # 10
        (99.713, 1.7, None),
        (-17.217, 0.55, (1.83481, 42.7)),
        (-54.641, 0.05, None),
        (54.907, 1.71, (1.95906, 17.5)),
        (-43.318, d15, None),  # 15
        (0.0, d16, None),  # 16: stop
        (10.638, 3.5, (1.55332, 71.7)),
        (-88.378, 1.86, None),
        (26.571, 0.5, (1.7725, 49.6)),
        (10.345, 0.44, None),  # 20
        (12.157, 0.5, (1.80518, 25.4)),
        (8.906, 3.65, (1.456, 90.3)),
        (-17.988, d23, None),
        (-608.977, 0.35, (1.7725, 49.6)),
        (7.642, 1.25, (1.6727, 32.1)),  # 25
        (20.43, d26, None),
        (22.032, 2.8, (1.7432, 49.3)),
        (-17.55, 0.46, (1.95906, 17.5)),
        (-34.185, d29, None),
        (0.0, 1.0, (1.51633, 64.1)),  # 30
        (0.0, 1.4, None),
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
