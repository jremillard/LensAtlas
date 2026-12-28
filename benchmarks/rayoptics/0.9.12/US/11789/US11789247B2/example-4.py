"""US11789247B2/example-4: zoom lens, 10 elements, 6 to 17.7 mm, f/2.06 to 4.12. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d8, d16, d18, d20
    1: (6.0, 2.06, 47.2, 20.0, 2.02, 3.8, 6.89),
    2: (9.59, 3.0, 37.85, 9.61, 4.25, 6.69, 7.0),
    3: (17.7, 4.12, 24.03, 2.22, 7.58, 15.39, 6.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 8.22656e-05, -5.11686e-07, 2.31259e-09, -5.57025e-12, 0.0),
    2: (0.0, 3.18137e-05, 1.93292e-08, -1.36345e-08, 1.34414e-10, -8.97496e-13),
    10: (0.0, -6.73529e-05, -4.40217e-07, 1.25535e-08, -3.35437e-10, 0.0),
    11: (0.0, 9.50766e-05, -3.20616e-07, 3.06524e-09, -1.45024e-10, 0.0),
    18: (0.0, 7.60043e-05, -1.62831e-06, 1.26575e-07, -7.3898e-09, 1.65076e-10),
}  # fmt: skip


def rows(d8, d16, d18, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.476, 1.4, (1.4971, 81.6)),  # 1
        (11.759, 3.65, None),
        (30.859, 1.0, (1.816, 46.6)),
        (9.361, 6.71, None),
        (-17.261, 0.75, (1.497, 81.5)),  # 5
        (-354.7, 0.1, None),
        (30.067, 2.12, (1.963, 24.1)),
        (176.162, d8, None),
        (0.0, 0.5, None),  # 9: stop
        (10.071, 3.42, (1.61881, 63.9)),  # 10
        (-37.037, 3.19, None),
        (-52.61, 0.5, (1.881, 40.1)),
        (7.624, 3.61, (1.497, 81.5)),
        (-25.637, 0.1, None),
        (22.723, 1.78, (1.59282, 68.6)),  # 15
        (-22.742, d16, None),
        (57.767, 0.55, (1.88202, 37.2)),
        (16.033, d18, None),
        (2843.253, 1.9, (1.816, 46.6)),
        (-28.065, d20, None),  # 20
        (0.0, 0.59, (1.51633, 64.1)),
        (0.0, 0.71, None),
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
