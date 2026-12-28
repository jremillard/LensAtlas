"""US11789247B2/example-2: zoom lens, 9 elements, 6 to 17.7 mm, f/2.88 to 4.63. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d8, d9, d14, d16, d18
    1: (6.0, 2.88, 47.2, 13.35, 3.27, 1.6, 2.54, 7.46),
    2: (9.54, 3.55, 38.0, 7.68, 1.38, 3.97, 5.11, 7.59),
    3: (17.7, 4.63, 24.03, 2.31, 1.0, 9.14, 11.47, 6.28),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 8.05532e-04, -2.26658e-05, 5.39564e-07, -6.98064e-09, 3.6396e-11, -7.49084e-15),
    4: (0.0, 7.52191e-04, -1.73757e-05, -9.7251e-08, 2.34512e-08, -6.48403e-10, 5.45807e-12),
    10: (0.0, -7.89213e-05, -1.20641e-06, 2.25737e-07, -1.40333e-08, 3.88982e-10, 0.0),
    11: (0.0, 2.61052e-04, -1.74853e-06, 2.19879e-07, -1.39561e-08, 4.53221e-10, 0.0),
    16: (0.0, 1.52183e-04, -9.45471e-06, 1.79871e-06, -1.98846e-07, 1.10274e-08, -2.40167e-10),
}  # fmt: skip


def rows(d8, d9, d14, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.235, 0.9, (1.95375, 32.3)),  # 1
        (8.426, 2.0, None),
        (19.344, 0.85, (1.59201, 67)),
        (8.427, 4.82, None),
        (-16.371, 0.55, (1.59282, 68.6)),  # 5
        (98.105, 0.1, None),
        (23.584, 1.77, (1.89286, 20.4)),
        (-487.486, d8, None),
        (0.0, d9, None),  # 9: stop
        (7.727, 2.76, (1.83441, 37.3)),  # 10
        (-46.21, 0.97, None),
        (1166.166, 0.45, (2.0033, 28.3)),
        (5.309, 4.74, (1.497, 81.5)),
        (-10.699, d14, None),
        (0.0, 0.5, (1.76802, 49.2)),  # 15
        (23.042, d16, None),
        (-86.366, 1.9, (1.72916, 54.7)),
        (-19.555, d18, None),
        (0.0, 0.59, (1.51633, 64.1)),
        (0.0, 0.71, None),  # 20
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, 1.2, None),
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
