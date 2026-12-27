"""US8432618B2/embodiment-5: zoom lens, 11 elements, 4.753 to 82.693 mm, f/2.94 to 4.71. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d20, d22
    1: (4.7532, 2.93828, 38.7944, 0.6, 28.4227, 5.2005, 5.9666, 0.916004),
    2: (29.9851, 3.85063, None, 21.4206, 4.6155, 5.9458, 13.8026, 0.856477),
    3: (82.6927, 4.70853, None, 29.6678, 2.1, 20.3876, 3.8881, 0.830184),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.92689e-05, -4.58057e-07, -5.97526e-09, 4.33448e-11),
    7: (0.0, 9.1315e-05, -1.44869e-06, 1.99894e-07, -4.3739e-09),
    15: (0.0, -5.59272e-04, -1.19257e-05, -8.8148e-07, -9.43841e-10),
    18: (0.0, -1.94842e-05, 2.0812e-06, -3.30036e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.47918, 1.15, (1.84666, 23.8)),  # 1
        (33.92561, 5.331, (1.497, 81.6)),
        (-428.4516, 0.15, None),
        (28.97697, 3.4, (1.72916, 54.7)),
        (70.5163, d5, None),  # 5
        (110.3264, 1.4, (1.85135, 40.1)),
        (7.64334, 4.0, None),
        (-26.94748, 0.8, (1.7725, 49.6)),
        (15.62717, 0.9868, None),
        (16.37548, 2.1, (1.92286, 20.9)),  # 10
        (0.0, d11, None),
        (0.0, 1.2, None),  # 12: stop
        (6.26581, 2.0, (1.48749, 70.4)),
        (104.0385, 2.6, None),
        (12.55302, 1.7, (1.80359, 40.8)),  # 15
        (-9.57525, 0.45, (1.90366, 31.3)),
        (9.59047, d17, None),
        (16.3446, 2.9, (1.60602, 57.4)),
        (-12.52151, 0.55, (1.68893, 31.2)),
        (-57.95643, d20, None),  # 20
        (0.0, 0.9, (1.51633, 64)),
        (0.0, d22, None),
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
