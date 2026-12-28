"""US7982967B2/example-3: zoom lens, 11 elements, 5.15 to 25.96 mm, f/2.77 to 3.96. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d19, d21, d23, d25
    1: (5.15, 2.77, 34.1, 0.7, 27.77, 8.8, 6.75, 2.81, 4.79, 1.004656),
    2: (13.06, 4.01, 16.53, 11.3, 14.47, 1.97, 6.61, 4.92, 11.87, 1.010587),
    3: (100.0, 6.0, 2.22, 44.83, 2.49, 1.5, 14.52, 15.18, 7.28, 0.994163),
    4: (6.69, 3.2, 30.09, 2.28, 24.09, 4.95, 7.12, 3.83, 5.68, 0.988861),
    5: (25.96, 3.96, 8.49, 26.44, 5.07, 6.15, 6.11, 8.29, 15.8, 0.989945),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-1.707, 1.5474e-04, -2.14388e-07, 7.69038e-09),
    14: (-10.9201, 6.10142e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (114.094, 1.3, (1.8061, 33.3)),  # 1
        (40.231, 3.6, (1.497, 81.5)),
        (-295.208, 0.2, None),
        (41.905, 2.6, (1.63854, 55.4)),
        (465.512, d5, None),  # 5
        (215.06, 1.0, (1.883, 40.8)),
        (7.924, 3.6, None),
        (-23.615, 0.7, (1.83481, 42.7)),
        (53.407, 0.2, None),
        (18.326, 2.0, (1.94595, 18)),  # 10
        (395.445, d11, None),
        (0.0, d12, None),  # 12: stop
        (9.181, 3.0, (1.58313, 59.4)),
        (-123.511, 2.16, None),
        (22.719, 0.7, (1.84666, 23.9)),  # 15
        (9.079, 0.8, None),
        (27.197, 2.0, (1.48749, 70.2)),
        (-16.622, 0.3, None),
        (0.0, d19, None),
        (-33.467, 1.0, (1.48749, 70.2)),  # 20
        (86.922, d21, None),
        (17.364, 2.0, (1.48749, 70.2)),
        (508.631, d23, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, d25, None),  # 25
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
