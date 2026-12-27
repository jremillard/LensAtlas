"""US10678034B2/example-1: zoom lens, 18 elements, 16.4 to 34 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d13, d16, d24, d32
    1: (16.4, 2.85, 53.9, 25.6, 5.565, 3.0, 12.0, 27.426),
    2: (23.5, 2.84, None, 10.0, 12.41, 9.997, 5.006, 36.177),
    3: (34.0, 2.85, None, 2.0, 5.867, 14.864, 1.2, 49.659),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.21315e-06, -2.13704e-09, -5.22294e-12, 7.8963e-15),
    2: (-1.0, 9.8661e-06, -4.32155e-09, 1.14702e-10, -3.66795e-13),
    3: (0.0, -2.67699e-06, 1.28816e-10, 4.17268e-11, -1.97814e-13),
    24: (0.0, -1.85215e-06, 1.82819e-10, 7.49821e-12, -1.11725e-14),
    32: (0.0, 1.6769e-05, 8.61235e-09, 1.61417e-11, 9.86306e-15),
}  # fmt: skip


def rows(d8, d13, d16, d24, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (144.72719, 3.0, (1.7669, 46.9)),  # 1
        (16.78385, 12.144, None),
        (-146.50988, 1.7, (1.7669, 46.9)),
        (112.0799, 2.219, None),
        (-201.75172, 1.7, (1.497, 81.7)),  # 5
        (50.54104, 1.2, None),
        (47.54818, 5.221, (1.7552, 27.6)),
        (-219.28043, d8, None),
        (46.75733, 3.989, (1.64769, 33.7)),
        (-272.45513, 0.1, None),  # 10
        (50.36118, 1.0, (1.84666, 23.8)),
        (19.87141, 4.835, (1.60342, 38)),
        (62.52826, d13, None),
        (48.51662, 6.297, (1.497, 81.7)),
        (-35.93964, 1.4, (1.84666, 23.8)),  # 15
        (-54.11218, d16, None),
        (0.0, 3.263, None),  # 17: stop
        (-42.29429, 1.3, (1.90366, 31.3)),
        (142.58723, 0.1, None),
        (81.26353, 3.89, (1.84666, 23.8)),  # 20
        (-56.98684, 2.0, None),
        (-67.55578, 1.3, (1.804, 46.6)),
        (33.77804, 3.516, (1.80518, 25.4)),
        (150.14014, d24, None),
        (32.07862, 7.401, (1.497, 81.7)),  # 25
        (-48.27408, 0.1, None),
        (44.80816, 8.054, (1.497, 81.7)),
        (-28.0, 1.5, (1.7495, 35.2)),
        (112.01929, 0.5, None),
        (60.44099, 6.3, (1.497, 81.7)),  # 30
        (-60.0, 2.0, (1.8061, 41)),
        (983.65534, d32, None),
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
