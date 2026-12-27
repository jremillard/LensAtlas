"""US11150451B2/example-8: zoom lens, 12 elements, 51.5 to 242.5 mm, f/4.49 to 6.35. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d16, d20, d22
    1: (51.5, 4.49, 16.5, 3.189, 52.75, 12.22, 5.964, 15.98855),
    2: (147.0, 5.23, None, 50.971, 16.964, 8.654, 18.848, 16.006805),
    3: (242.5, 6.35, None, 61.368, 2.613, 2.561, 40.545, 16.055481),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -6.04393e-06, -5.13093e-09, -1.58013e-11),
}  # fmt: skip


def rows(d3, d8, d16, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (66.20579, 2.0, (1.8919, 37.1)),  # 1
        (46.51466, 9.965, (1.49782, 82.6)),
        (-253.04363, d3, None),
        (-113.59911, 1.5, (1.618, 63.3)),
        (96.53848, 1.543, None),  # 5
        (-75.73354, 1.5, (1.58913, 61.2)),
        (42.43845, 2.891, (1.84666, 23.8)),
        (109.64148, d8, None),
        (0.0, 1.0, None),  # 9: stop
        (23.81391, 4.594, (1.61881, 63.9)),  # 10
        (-192.35661, 11.074, None),
        (-109.3216, 1.5, (1.95375, 32.3)),
        (18.85959, 3.991, (1.49782, 82.6)),
        (-49.11786, 10.482, None),
        (42.16349, 3.131, (1.69895, 30.1)),  # 15
        (-192.85659, d16, None),
        (-58.0091, 3.101, (1.62004, 36.4)),
        (-24.00528, 3.399, None),
        (-20.05219, 1.5, (1.618, 63.3)),
        (56.15912, d20, None),  # 20
        (-99.07327, 3.231, (1.48749, 70.3)),
        (-69.36557, d22, None),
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
