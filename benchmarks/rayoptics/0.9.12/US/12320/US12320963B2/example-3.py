"""US12320963B2/example-3: zoom lens, 16 elements, 14.42 to 33.95 mm, f/4.08 to 4.12. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d8, d18, d23, d25, d27
    1: (14.42, 4.08, 53.26, 27.76, 4.14, 1.4, 7.46, 3.78),
    2: (24.42, 4.08, None, 8.0, 2.93, 2.29, 6.57, 17.21),
    3: (33.95, 4.12, None, 2.38, 1.3, 1.88, 6.97, 32.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -4.03233e-05, 2.8431e-07, -1.85419e-09, 6.48125e-12, -1.22378e-14, 9.28892e-18),
    4: (-0.560601, -6.16452e-05, 2.38219e-07, -1.71089e-09, -6.46493e-12, 6.50194e-14, -1.76965e-16),
    22: (0.0, -1.67837e-05, -3.64843e-08, 1.07618e-09, -1.2435e-11, 7.09601e-14, 0.0),
    23: (0.0, 1.93177e-05, -1.27575e-07, 6.12378e-10, -8.15372e-12, 4.33482e-14, 0.0),
    26: (0.0, 2.55101e-05, -2.64846e-07, -4.5496e-10, 8.83199e-12, -3.33076e-14, 0.0),
    27: (0.0, 3.69079e-05, -2.56285e-07, 4.52183e-10, 1.4725e-12, -6.14678e-15, 0.0),
}  # fmt: skip


def rows(d8, d18, d23, d25, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (53.599, 1.4, (1.7725, 49.6)),  # 1
        (18.113, 5.22, None),
        (22.075, 2.2, (1.58313, 59.4)),
        (10.628, 10.87, None),
        (-44.745, 1.0, (1.497, 81.5)),  # 5
        (57.018, 0.2, None),
        (34.464, 5.0, (1.834, 37.2)),
        (-232.206, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (28.19, 0.9, (1.95375, 32.3)),  # 10
        (16.928, 4.39, (1.6398, 34.5)),
        (92.174, 0.15, None),
        (22.781, 0.9, (1.91082, 35.3)),
        (13.865, 7.08, (1.51633, 64.1)),
        (-77.716, 1.33, None),  # 15
        (-101.166, 0.7, (1.72047, 34.7)),
        (22.54, 2.37, (2.00069, 25.5)),
        (52.661, d18, None),
        (27.758, 0.9, (1.804, 46.5)),
        (13.29, 6.78, (1.497, 81.5)),  # 20
        (-85.129, 0.2, None),
        (31.208, 6.99, (1.497, 81.5)),
        (-21.124, d23, None),
        (97.737, 0.75, (1.804, 46.5)),
        (22.02, d25, None),  # 25
        (-83.892, 1.6, (1.854, 40.4)),
        (1997.53, d27, None),
        (-426.907, 5.12, (1.48749, 70.2)),
        (-49.575, 14.99, None),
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
