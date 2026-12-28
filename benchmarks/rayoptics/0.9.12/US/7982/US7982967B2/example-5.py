"""US7982967B2/example-5: zoom lens, 11 elements, 5.12 to 26.13 mm, f/2.87 to 3.95. RayOptics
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
    1: (5.12, 2.87, 34.24, 0.7, 33.16, 8.25, 2.84, 5.87, 7.11, 0.988807),
    2: (12.25, 3.81, 17.56, 14.03, 17.52, 1.98, 3.26, 5.81, 14.39, 0.99641),
    3: (146.99, 5.27, 1.51, 59.02, 1.48, 1.48, 8.38, 16.97, 9.58, 0.991429),
    4: (6.46, 3.2, 30.94, 2.59, 28.54, 4.96, 3.52, 6.13, 8.08, 0.992921),
    5: (26.13, 3.95, 8.43, 33.79, 7.22, 5.22, 1.9, 6.7, 20.59, 1.001932),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-1.47174, 7.5383e-05, 3.99057e-08, -1.91817e-09),
    14: (5.37662, 2.13359e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (124.971, 1.6, (1.8061, 33.3)),  # 1
        (46.299, 4.8, (1.497, 81.5)),
        (-362.872, 0.2, None),
        (47.297, 3.7, (1.63854, 55.4)),
        (315.816, d5, None),  # 5
        (82.996, 1.0, (1.883, 40.8)),
        (8.082, 4.2, None),
        (-22.909, 0.7, (1.83481, 42.7)),
        (52.841, 0.2, None),
        (19.73, 2.0, (1.94595, 18)),  # 10
        (689.144, d11, None),
        (0.0, d12, None),  # 12: stop
        (9.995, 3.0, (1.58313, 59.4)),
        (-65.864, 2.96, None),
        (23.488, 0.7, (1.84666, 23.9)),  # 15
        (9.058, 0.8, None),
        (20.907, 2.0, (1.48749, 70.2)),
        (-22.252, 0.3, None),
        (0.0, d19, None),
        (-20.003, 1.0, (1.48749, 70.2)),  # 20
        (-126.687, d21, None),
        (22.124, 2.0, (1.48749, 70.2)),
        (-69.297, d23, None),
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
