"""US8184377B2/embodiment-5: zoom lens, 12 elements, 5.15 to 103 mm, f/2.87 to 3.91. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d19, d21, d24
    1: (5.15, 2.87, 37.9, 0.78, 33.2, 11.86, 1.26, 16.73, 7.47),
    2: (8.13, 3.11, None, 8.42, 15.64, 14.79, 3.97, 14.48, 7.01),
    3: (23.07, 3.3, None, 36.61, 4.89, 10.33, 9.01, 8.65, 7.8),
    4: (103.0, 3.91, None, 59.17, 1.62, 1.57, 10.99, 7.17, 7.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-600.511, -3.47482e-05, -2.10099e-07, 0.0, 0.0),
    13: (2.30042, -1.82916e-04, -2.13114e-06, -1.06313e-08, -1.07559e-09),
    14: (-10.0023, 6.90199e-05, -3.08796e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (88.862, 1.3, (1.90366, 31.3)),  # 1
        (50.706, 6.58, (1.43387, 95.1)),
        (-294.7, 0.18, None),
        (46.692, 4.6, (1.60311, 60.6)),
        (201.469, d5, None),  # 5
        (209.273, 0.65, (1.91082, 35.3)),
        (8.482, 3.68, None),
        (-39.316, 0.5, (1.83481, 42.7)),
        (24.823, 0.56, None),
        (20.991, 1.97, (2.00178, 19.3)),  # 10
        (-276.414, d11, None),
        (0.0, d12, None),  # 12: stop
        (12.722, 2.15, (1.58313, 59.4)),
        (-42.406, 3.73, None),
        (37.545, 0.6, (2.00069, 25.5)),  # 15
        (11.693, 0.3, None),
        (14.132, 1.91, (1.51742, 52.4)),
        (-16.875, 0.3, None),
        (0.0, d19, None),
        (-165.497, 0.55, (1.59282, 68.6)),  # 20
        (12.483, d21, None),
        (14.63, 3.28, (1.6968, 55.5)),
        (-20.789, 0.5, (1.94595, 18)),
        (-41.827, d24, None),
        (0.0, 0.8, (1.51633, 64.1)),  # 25
        (0.0, 0.5, None),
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
