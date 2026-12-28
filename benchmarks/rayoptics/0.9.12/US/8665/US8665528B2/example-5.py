"""US8665528B2/example-5: zoom lens, 7 elements, 4.12 to 19.4 mm, f/2.88 to 6.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d14, d16
    1: (4.12, 2.88, 39.61, 14.04, 3.84, 2.58, 0.5, 0.518041),
    2: (11.79, 5.14, 18.2, 2.83, 13.84, 1.87, 1.0, 0.527473),
    3: (19.4, 6.08, 11.3, 0.46, 23.84, 1.17, 1.51, 0.541187),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (171.859, -1.64078e-04, 2.06163e-07, 4.27964e-08, -6.21705e-11, -1.14345e-11, 0.0),
    2: (-1.14617, 4.28021e-04, -4.99773e-06, 1.14281e-07, 1.1417e-08, -2.52677e-10, 6.97497e-13),
    5: (-1.12886, 9.44942e-04, -3.83783e-06, 1.38766e-06, 0.0, 0.0, 0.0),
    8: (-14.6489, 1.40536e-03, -5.22821e-05, -4.25627e-05, 0.0, 0.0, 0.0),
    9: (4.23754, -5.39069e-04, 2.65822e-05, -4.24268e-05, -2.01686e-11, 0.0, 0.0),
    11: (-3.80856, 6.85871e-04, -1.6645e-05, 2.03099e-07, 3.89238e-09, 4.75889e-10, 0.0),
    12: (-293.401, 7.21385e-04, -1.02932e-05, -8.49219e-08, 0.0, 9.35952e-10, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (93.993, 0.7, (1.883, 40.8)),  # 1
        (4.791, 1.94, None),
        (8.772, 1.55, (2.14352, 17.8)),
        (14.64, d4, None),
        (4.591, 2.5, (1.85135, 40.1)),  # 5
        (-34.92, 0.5, (1.80518, 25.5)),
        (3.579, 0.63, None),
        (9.086, 1.3, (1.55332, 71.7)),
        (-9.839, 0.46, None),
        (0.0, d10, None),  # 10: stop
        (22.267, 1.4, (1.58313, 59.5)),
        (-59.189, d12, None),
        (50.0, 1.0, (1.51633, 64.1)),
        (-50.0, d14, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 15
        (0.0, d16, None),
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
