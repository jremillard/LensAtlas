"""US8184377B2/embodiment-3: zoom lens, 12 elements, 3.85 to 114.99 mm, f/2.87 to 5.76. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d18, d21, d23
    1: (3.85, 2.87, 45.7, 0.78, 37.08, 5.42, 1.95, 1.63, 7.81),
    2: (7.4, 3.78, None, 4.47, 21.57, 1.25, 2.03, 6.1, 9.55),
    3: (21.13, 4.65, None, 26.76, 7.65, 2.59, 2.03, 11.34, 15.37),
    4: (114.99, 5.76, None, 53.64, 1.59, 1.34, 2.06, 24.09, 8.61),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (-0.888155, -5.86626e-05, -2.32149e-07, -3.41828e-09),
    13: (-0.216367, -6.54315e-06, 2.96112e-07, -2.57814e-08),
    14: (-10.0023, 3.61034e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d18, d21, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (79.548, 1.4, (2.00069, 25.5)),  # 1
        (48.163, 4.93, (1.497, 81.5)),
        (46140.146, 0.15, None),
        (47.433, 3.21, (1.7725, 49.6)),
        (153.622, d5, None),  # 5
        (180.621, 1.1, (1.883, 40.8)),
        (9.363, 4.17, None),
        (77.921, 1.0, (1.8596, 40.4)),
        (10.888, 2.59, None),
        (18.975, 2.23, (1.94595, 18)),  # 10
        (105.9, d11, None),
        (0.0, d12, None),  # 12: stop
        (7.739, 2.9, (1.58313, 59.4)),
        (19.349, 3.62, None),
        (16.658, 0.7, (1.80518, 25.4)),  # 15
        (7.512, 0.22, None),
        (8.191, 2.59, (1.48749, 70.2)),
        (-9.227, d18, None),
        (-7.147, 0.55, (1.7725, 49.6)),
        (-22.848, 1.0, (1.48749, 70.2)),  # 20
        (-16.607, d21, None),
        (29.15, 1.7, (1.48749, 70.2)),
        (-37.23, d23, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.8, None),  # 25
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
