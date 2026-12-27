"""US8004772B2/table-68: zoom lens, 7 elements, 4.304 to 23.994 mm, f/2.92 to 7.22. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15
    1: (4.3036, 2.92255, 43.8656, 11.44, 0.9832, 4.5442, 1.050739),
    2: (10.4658, 5.16214, None, 3.5088, 10.2556, 2.6796, 1.061243),
    3: (23.9944, 7.21745, None, 0.15, 26.1962, 1.3884, 1.017529),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.44936e-04, -4.544e-06, 5.72566e-08, 0.0),
    2: (-1.4888, 1.58237e-03, 2.31084e-06, -5.39884e-07, 4.21354e-08),
    5: (-0.435869, -7.86886e-05, -3.25838e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (132.954, 1.35, (1.883, 40.8)),  # 1
        (4.687, 1.468, None),
        (6.819, 1.6, (1.92287, 18.9)),
        (11.042, d4, None),
        (4.17, 2.0, (1.77632, 52.6)),  # 5
        (10.887, 0.5, (1.64619, 31.8)),
        (3.663, 0.48, None),
        (8.276, 0.5, (1.76287, 27.7)),
        (4.018, 2.0, (1.60281, 56)),
        (-11.076, 0.3, None),  # 10
        (0.0, d11, None),  # 11: stop
        (-90.896, 1.6, (1.60311, 60.6)),
        (-17.486, d13, None),
        (0.0, 1.4, (1.51633, 64.1)),
        (0.0, d15, None),  # 15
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
