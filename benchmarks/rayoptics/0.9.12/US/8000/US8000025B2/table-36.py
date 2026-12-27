"""US8000025B2/table-36: zoom lens, 12 elements, 4.303 to 47.523 mm, f/3.26 to 5.09. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d23
    1: (4.3029, 3.26492, 42.5386, 0.305, 15.6472, 3.8128, 3.912, 0.882266),
    2: (13.8431, 4.27074, None, 8.7705, 5.0952, 3.803, 8.5617, 0.877912),
    3: (47.5229, 5.09421, None, 18.1561, 1.24, 12.8535, 2.849, 0.873684),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    16: (-0.0941, -1.77662e-03, -2.08421e-04, 6.73317e-05, -2.73729e-05, 5.3886e-06, -5.55659e-07, 2.29993e-08),
    20: (0.0, -7.79344e-04, 6.10144e-05, -8.72399e-06, 2.05822e-07, 1.30044e-08, -4.94628e-10, 4.06152e-13),
    21: (0.0, -9.00147e-04, 7.98337e-05, -1.3433e-05, 7.25279e-07, -1.80856e-08, 3.94194e-10, -6.62551e-12),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (29.002, 0.75, (1.84666, 23.8)),  # 1
        (19.091, 0.01, (1.56732, 42.8)),
        (19.091, 2.847, (1.497, 81.6)),
        (103.181, 0.15, None),
        (19.835, 2.179, (1.72916, 54.7)),  # 5
        (64.491, d6, None),
        (41.936, 0.4, (1.883, 40.8)),
        (5.21, 2.92, None),
        (-29.767, 0.4, (1.7859, 43.9)),
        (12.335, 0.475, None),  # 10
        (10.211, 1.341, (1.94595, 18)),
        (47.24, d12, None),
        (0.0, 0.3, None),  # 13: stop
        (4.308, 1.767, (1.497, 81.6)),
        (8241.759, 1.156, None),  # 15
        (8.465, 1.399, (1.80359, 40.8)),
        (49.22, 0.01, (1.56732, 42.8)),
        (49.22, 0.4, (1.84666, 23.8)),
        (5.286, d19, None),
        (11.768, 1.578, (1.51788, 70.1)),  # 20
        (-1903.051, d21, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d23, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
