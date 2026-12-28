"""US7177094B2/example-5: zoom lens, 9 elements, 6.008 to 14.497 mm, f/2.85 to 4.37. RayOptics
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
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d8, d14, d16
    1: (6.00754, 2.8495, 32.6, 14.07403, 1.39969, 6.73599),
    2: (9.32975, 3.5727, 21.6, 7.43206, 9.03177, 5.75394),
    3: (14.49731, 4.37, 13.9, 1.49953, 6.40046, 14.3098),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -6.0228e-04, -1.9006e-05, 4.0887e-07, -4.9789e-08),
    10: (0.0, -2.8288e-04, -4.3087e-06, -4.8342e-07, 0.0),
    15: (0.0, 1.4603e-05, -9.3569e-08, 2.0899e-07, 0.0),
    17: (0.0, -1.8274e-04, 1.4781e-06, -1.265e-07, 0.0),
}  # fmt: skip


def rows(d8, d14, d16):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (17.986, 1.2, (1.7859, 44.2)),  # 1
        (8.3182, 2.9, None),
        (0.0, 12.5, (1.7859, 44.2)),
        (0.0, 0.3, None),
        (72.7266, 0.9, (1.58313, 59.38)),  # 5
        (5.2266, 0.44, None),
        (7.1726, 1.9, (1.834, 37.16)),
        (22.4388, d8, None),
        (0.0, 1.0, None),  # 9: stop
        (5.2528, 2.5, (1.7432, 49.34)),  # 10
        (10.0, 0.7, (1.84666, 23.78)),
        (4.6454, 0.8, None),
        (13.3752, 1.5, (1.72916, 54.68)),
        (-37.9999, d14, None),
        (10.5633, 1.4, (1.48749, 70.23)),  # 15
        (15.0339, d16, None),
        (38.6419, 2.1, (1.7432, 49.34)),
        (-11.0, 0.8, (1.84666, 23.78)),
        (-30.508, 0.66, None),
        (0.0, 1.44, (1.54771, 62.84)),  # 20
        (0.0, 0.8, None),
        (0.0, 0.6, (1.51633, 64.14)),
        (0.0, 1.3598, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
