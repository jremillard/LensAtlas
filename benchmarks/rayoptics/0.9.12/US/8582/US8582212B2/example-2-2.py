"""US8582212B2/example-2-2: zoom lens, 11 elements, 14.28 to 41.159 mm, f/3.57 to 5.78. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d15, d19
    1: (14.28, 3.57, 40.81, 31.652, 3.576, 3.08),
    2: (24.22, 4.59, None, 16.183, 2.148, 19.978),
    3: (41.159, 5.78, None, 1.06, 9.91, 27.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 5.9559e-05, -1.3717e-07, 4.9357e-10, 0.0),
    4: (-3.7825, 1.0523e-04, -4.1784e-07, 1.2064e-09, -2.9471e-12),
    15: (-1.7648, 2.9298e-05, -4.1055e-08, 2.0913e-09, -1.4188e-11),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1152.787, 1.8, (1.7725, 49.6)),  # 1
        (16.501, 2.116, None),
        (32.509, 2.0, (1.52542, 55.78)),
        (15.856, 6.883, None),
        (28.166, 2.73, (1.84666, 23.78)),  # 5
        (62.914, d6, None),
        (40.635, 2.31, (1.883, 40.76)),
        (-125.587, 4.748, None),
        (0.0, 0.53, None),  # 9: stop
        (13.681, 3.395, (1.497, 81.54)),  # 10
        (-49.367, 1.035, (1.91082, 35.25)),
        (19.152, 6.447, None),
        (24.97, 2.013, (1.58267, 46.42)),
        (11.093, 5.178, (1.497, 81.54)),
        (-24.504, d15, None),  # 15
        (-19.566, 2.012, (1.8081, 22.76)),
        (-14.844, 2.843, None),
        (-14.665, 1.0, (1.834, 37.16)),
        (-42.193, d19, None),
        (119.278, 2.297, (1.7859, 44.2)),  # 20
        (-141.669, 11.3, None),
        (0.0, 4.0, (1.51633, 64.14)),
        (0.0, 0.8, None),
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
