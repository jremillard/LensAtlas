"""US10295806B2/embodiment-23: zoom lens, 19 elements, 18.54 to 55.51 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 22

POSITIONS = {  # focal length, F-number, half field, d10, d15, d22, d27, d31, d33
    1: (18.54, 4.12, 38.6, 46.51, 6.31, 20.85, 1.69, 2.71, 2.0),
    2: (29.84, 4.12, 26.38, 26.63, 14.16, 13.54, 5.24, 19.48, 1.02),
    3: (55.51, 4.12, 14.93, 6.76, 29.87, 2.71, 29.11, 8.71, 2.9),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (7.64638, 2.12042e-06, -8.90408e-10, 8.06173e-14),
    26: (0.291276, -1.74556e-06, 6.36141e-09, 1.16682e-11),
    27: (131.905, 5.86371e-06, 1.09056e-08, 2.96638e-11),
    32: (8.11527, -5.96871e-06, -4.25357e-09, -6.80723e-11),
    33: (2.52144, -3.98092e-06, -2.93962e-09, -5.9817e-11),
}  # fmt: skip


def rows(d10, d15, d22, d27, d31, d33):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (100.485, 2.63, (1.65844, 50.9)),  # 1
        (28.898, 13.75, None),
        (-69.325, 1.65, (1.8208, 42.7)),
        (66.191, 0.17, None),
        (63.786, 2.19, (1.92286, 18.9)),  # 5
        (111.316, 2.06, None),
        (109.452, 5.15, (1.48749, 70.2)),
        (-82.043, 0.17, None),
        (195.536, 1.51, (1.92286, 18.9)),
        (94.636, d10, None),  # 10
        (177.186, 1.12, (1.92286, 18.9)),
        (53.531, 3.43, (1.9165, 31.6)),
        (-148.382, 0.56, None),
        (44.694, 2.8, (1.757, 47.8)),
        (373.256, d15, None),  # 15
        (0.0, 1.5, None),
        (-75.512, 0.77, (1.85025, 30.1)),
        (44.397, 2.58, None),
        (-65.45, 0.81, (1.51633, 64.1)),
        (55.19, 2.22, (1.95906, 17.5)),  # 20
        (-127.585, 2.3, None),
        (0.0, d22, None),  # 22: stop
        (819.467, 0.86, (1.76182, 26.5)),
        (40.64, 3.2, (1.53775, 74.7)),
        (-77.279, 0.17, None),  # 25
        (31.896, 6.41, (1.4971, 81.6)),
        (-217.262, d27, None),
        (-60.051, 1.36, (1.43875, 94.9)),
        (-40.842, 0.17, None),
        (59.521, 1.01, (1.68893, 31.1)),  # 30
        (25.836, d31, None),
        (85.927, 7.17, (1.497, 81.5)),
        (-69.93, d33, None),
        (-47.91, 1.18, (1.9165, 31.6)),
        (-282.85, 1.97, None),  # 35
        (168.871, 3.54, (1.83481, 42.7)),
        (-65.536, 37.13, None),
        (0.0, 2.39, (1.51633, 64.1)),
        (0.0, 1.0, None),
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
    # From surface 37, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[36:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
