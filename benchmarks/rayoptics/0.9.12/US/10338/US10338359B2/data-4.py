"""US10338359B2/data-4: zoom lens, 14 elements, 3.93 to 153.51 mm, f/1.65 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d16, d23, d25
    1: (3.93, 1.65, 40.4, 0.6, 30.23, 5.89, 3.79, 2.69),
    2: (38.53, 3.0, None, 24.73, 6.1, 1.69, 8.22, 2.46),
    3: (153.51, 4.9, None, 30.03, 0.8, 0.6, 1.9, 9.88),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (-0.875166, 1.75023e-05, -1.02628e-08, -8.89143e-10, 7.90532e-12),
    22: (0.343978, -2.9673e-04, -5.98295e-06, 6.36801e-08, -2.77317e-09),
    23: (1.54412, 9.10712e-05, -5.62864e-06, 1.81095e-07, -3.72419e-09),
}  # fmt: skip


def rows(d7, d15, d16, d23, d25):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (62.576, 1.3, (1.85478, 24.8)),  # 1
        (37.07, 4.95, (1.497, 81.5)),
        (252.281, 0.15, None),
        (41.949, 2.92, (1.59522, 67.7)),
        (151.204, 0.1, None),  # 5
        (30.883, 3.01, (1.59522, 67.7)),
        (75.09, d7, None),
        (83.213, 0.6, (1.95375, 32.3)),
        (7.196, 2.77, None),
        (34.663, 0.5, (1.804, 46.6)),  # 10
        (12.136, 2.33, None),
        (-18.151, 0.5, (1.7725, 49.6)),
        (57.022, 0.1, None),
        (20.195, 2.03, (1.95906, 17.5)),
        (-58.079, d15, None),  # 15
        (0.0, d16, None),  # 16: stop
        (12.268, 3.27, (1.7645, 49.1)),
        (162.077, 5.16, None),
        (21.45, 0.45, (2.001, 29.1)),
        (6.779, 3.06, (1.497, 81.5)),  # 20
        (32.75, 1.11, None),
        (8.568, 3.25, (1.497, 81.5)),
        (-16.698, d23, None),
        (-97.247, 0.4, (1.95375, 32.3)),
        (8.073, d25, None),  # 25
        (14.299, 2.14, (1.76182, 26.5)),
        (-19.21, 2.29, None),
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, 0.5, None),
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
