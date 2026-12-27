"""US8212913B2/table-33: zoom lens, 11 elements, 4.757 to 82.557 mm, f/2.92 to 5.07. RayOptics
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
    1: (4.7567, 2.91683, 38.5428, 0.6, 29.5598, 5.7531, 6.257, 0.879794),
    2: (33.0001, 3.47905, None, 23.2693, 3.4821, 2.9568, 13.0162, 0.864279),
    3: (82.5572, 5.06796, None, 28.7251, 2.4, 23.3811, 3.4581, 0.859592),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.79995e-05, 2.21401e-07, -2.93029e-09, 2.64752e-11),
    15: (0.0, -2.84299e-04, -1.82002e-06, -3.20703e-07, 7.71955e-09),
    18: (0.0, -3.8148e-05, 1.94606e-06, -2.8914e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.26228, 1.15, (2.2, 24)),  # 1
        (29.58825, 5.2766, (1.497, 81.6)),
        (409.30698, 0.15, None),
        (27.49451, 3.8724, (1.75375, 48.2)),
        (73.18604, d5, None),  # 5
        (29.00749, 0.7, (2, 40)),
        (8.5175, 4.4, None),
        (-21.83943, 0.8, (1.78385, 43.7)),
        (13.18575, 1.3967, None),
        (18.56196, 1.676, (1.99537, 20.7)),  # 10
        (-290.97026, d11, None),
        (0.0, 1.2, None),  # 12: stop
        (8.73101, 1.5491, (1.70451, 55)),
        (134.42539, 1.9166, None),
        (10.87085, 1.8983, (1.73241, 52.3)),  # 15
        (-9.41755, 0.45, (1.74673, 33.9)),
        (6.48549, d17, None),
        (13.62788, 2.5, (1.487, 70.4)),
        (-12.50777, 0.45, (1.83294, 27.9)),
        (-20.88993, d20, None),  # 20
        (0.0, 0.78, (1.5168, 64.2)),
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
