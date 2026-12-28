"""US12517333B2/example-4: zoom lens, 9 elements, 26.52 to 55 mm, f/4.63 to 6.49. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d13, d16, d18, d20
    1: (26.52, 4.63, 34.19, 47.8, 12.86, 4.53, 2.5, 11.57),
    2: (40.09, 5.88, 26.4, 18.28, 15.19, 2.19, 11.89, 11.28),
    3: (55.0, 6.49, 20.54, 1.05, 14.62, 2.76, 21.29, 11.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.73506e-05, -5.81504e-08, 2.33643e-10, -4.73065e-13, 3.72284e-16),
    4: (278.976, 1.77155e-05, -5.7309e-08, 2.47146e-10, -5.30598e-13, 4.44306e-16),
    17: (0.0, -1.1524e-04, 1.0898e-07, 1.09284e-09, -9.51817e-12, 2.49887e-14),
    18: (0.0, -1.4213e-04, 2.49994e-07, 5.94173e-11, -4.17813e-12, 1.06545e-14),
}  # fmt: skip


def rows(d6, d13, d16, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-1120.94, 1.4, (1.63854, 55.4)),  # 1
        (29.481, 9.39, None),
        (-105.871, 3.3, (1.5311, 55.9)),
        (-390.341, 0.15, None),
        (37.169, 5.61, (2.001, 29.1)),  # 5
        (55.239, d6, None),
        (22.578, 3.84, (1.8515, 40.8)),
        (-4398.814, 3.78, None),
        (-49.047, 3.04, (1.76182, 26.5)),
        (19.94, 0.38, None),  # 10
        (38.988, 1.7, (1.7725, 49.6)),
        (-50.78, 1.49, None),
        (0.0, d13, None),  # 13: stop
        (0.0, 8.31, None),
        (-60.43, 2.44, (1.53775, 74.7)),  # 15
        (-28.373, d16, None),
        (27.547, 3.42, (1.5311, 55.9)),
        (19.381, d18, None),
        (-476.759, 2.53, (1.98612, 16.5)),
        (-139.384, d20, None),  # 20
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
