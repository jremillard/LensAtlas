"""US11789247B2/example-1: zoom lens, 8 elements, 6 to 12.38 mm, f/2.88 to 5.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d15
    1: (6.0, 2.88, 46.45, 7.64, 3.34, 2.45, 1.7),
    2: (9.05, 4.22, 39.34, 3.16, 4.24, 5.48, 1.47),
    3: (12.38, 5.05, 32.51, 0.82, 5.16, 8.72, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -8.36439e-05, 3.41103e-06, -9.54119e-08, 1.28048e-09, -7.35758e-12, 0.0),
    2: (-1.24102, 5.48667e-04, 1.16108e-05, -1.97426e-07, 3.70591e-09, 9.34613e-11, -4.05034e-12),
    7: (0.0, 1.64476e-04, 3.78316e-05, -2.00105e-06, 2.94231e-07, 0.0, 0.0),
    8: (0.0, 1.08433e-03, 7.32778e-05, -5.20671e-06, 9.5419e-07, 0.0, 0.0),
    13: (0.0, 3.19027e-04, -4.58444e-06, 1.72664e-07, -4.28575e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.469, 0.85, (1.88202, 37.2)),  # 1
        (5.27, 5.12, None),
        (-13.042, 0.55, (1.51633, 64.1)),
        (15.996, 2.2, (2.001, 29.1)),
        (-55.489, d5, None),  # 5
        (0.0, 0.3, None),  # 6: stop
        (5.724, 2.34, (1.85135, 40.1)),
        (46.456, 1.02, None),
        (165.815, 0.4, (2.0033, 28.3)),
        (4.081, 2.72, (1.59282, 68.6)),  # 10
        (-9.494, d11, None),
        (-17.126, 0.5, (1.76802, 49.2)),
        (-129.193, d13, None),
        (28.782, 2.7, (1.72916, 54.7)),
        (-47.021, d15, None),  # 15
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
