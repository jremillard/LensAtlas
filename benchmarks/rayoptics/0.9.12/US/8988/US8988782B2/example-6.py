"""US8988782B2/example-6: zoom lens, 8 elements, 3.69 to 24.5 mm, f/2.88 to 6.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (3.69, 2.88, 41.81, 17.73, 0.83, 1.68, 4.29),
    2: (13.5, 4.48, 16.01, 2.43, 9.61, 3.13, 4.52),
    3: (24.5, 6.08, 8.99, 0.55, 13.02, 11.61, 3.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (20849.6, -2.05393e-04, 4.1729e-06, -5.54194e-08, 4.67122e-11),
    2: (-1.68876, 8.09243e-04, -1.63884e-05, 3.25982e-07, -6.99092e-09),
    6: (-0.278645, -2.45568e-04, -1.28484e-05, 1.89186e-06, -2.43697e-07),
    7: (26221.5, 4.44292e-04, -7.14736e-06, 1.35959e-06, -2.64464e-07),
    12: (0.106035, -1.55777e-04, -1.73352e-05, 2.91267e-07, -1.21241e-07),
    17: (12.5668, 3.01186e-04, -1.29691e-05, 5.37167e-07, -8.76865e-09),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-1015.039, 0.7, (1.85135, 40.1)),  # 1
        (4.629, 1.92, None),
        (9.889, 1.4, (2.14352, 17.8)),
        (18.478, d4, None),
        (0.0, -0.3, None),  # 5
        (6.7, 1.82, (1.83441, 37.3)),
        (-626.225, 0.2, None),
        (7.125, 0.89, (1.497, 81.5)),
        (22.737, 0.4, (1.92286, 20.9)),
        (4.98, 1.2, None),  # 10
        (-27.503, 1.06, (1.55332, 71.7)),
        (-5.989, 0.5, None),
        (0.0, d13, None),  # 13: stop
        (39.108, 0.7, (1.48749, 70.2)),
        (10.54, d15, None),  # 15
        (20.962, 1.58, (1.58313, 59.4)),
        (-32.147, d17, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.15, None),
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
