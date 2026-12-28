"""US8976228B2/example-3: zoom lens, 11 elements, 15.64 to 59.57 mm, f/2.88 to 5.94. RayOptics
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
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d6, d12, d20, d21, d23
    1: (15.64, 2.88, 33.46, 1.0, 20.08, 0.5, 9.92, 5.41),
    2: (30.65, 4.58, 20.68, 7.62, 7.49, 5.63, 14.25, 6.73),
    3: (59.57, 5.94, 11.16, 19.81, 0.7, 1.18, 30.32, 5.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1967.12, 1.56634e-06, -2.85082e-09, 0.0, 0.0),
    8: (0.0439249, 6.18877e-06, 1.10403e-07, -5.35382e-10, 5.7748e-12),
    13: (-0.784128, 8.48751e-06, -3.57373e-07, 7.93069e-09, -2.03928e-10),
    14: (-197.472, 1.20159e-05, -1.42408e-07, -7.66982e-09, 0.0),
    23: (-2.36065, -1.42384e-05, -1.05254e-07, 9.12861e-10, -2.34e-12),
}  # fmt: skip


def rows(d6, d12, d20, d21, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (300.187, 1.7, (1.84666, 23.9)),  # 1
        (82.0, 0.12, None),
        (87.0, 2.8, (1.7725, 49.6)),
        (-566.162, 0.15, None),
        (48.774, 2.4, (1.7725, 49.6)),  # 5
        (167.526, d6, None),
        (537.928, 1.3, (1.84954, 40.1)),
        (15.093, 5.39, None),
        (-48.852, 0.9, (1.6968, 55.5)),
        (72.771, 0.15, None),  # 10
        (23.669, 2.2, (1.94595, 18)),
        (54.87, d12, None),
        (14.287, 2.6, (1.84954, 40.1)),
        (140.012, 0.15, None),
        (11.926, 3.6, (1.7725, 49.6)),  # 15
        (-157.866, 0.5, (1.80518, 25.5)),
        (7.261, 1.6, None),
        (-233.033, 1.7, (1.59282, 68.6)),
        (-32.336, 1.07, None),
        (0.0, d20, None),  # 20: stop
        (0.0, d21, None),
        (962.619, 4.4, (1.6935, 53.2)),
        (-35.905, d23, None),
        (0.0, 3.25, (1.51633, 64.1)),
        (0.0, 2.28, None),  # 25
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
