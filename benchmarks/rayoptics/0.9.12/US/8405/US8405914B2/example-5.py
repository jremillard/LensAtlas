"""US8405914B2/example-5: zoom lens, 11 elements, 6.87 to 19.57 mm, f/4.04 to 5.63. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d11, d14, d19, d21, d25
    1: (6.87, 4.04, 30.6, 0.45, 5.769, 5.035, 2.523, 3.526, 0.604041),
    2: (11.5, 4.77, None, 2.909, 3.31, 2.84, 2.878, 5.365, 0.593024),
    3: (19.57, 5.63, None, 5.012, 1.207, 0.5, 3.161, 7.423, 0.6116),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -1.00612e-04, -5.65833e-06, 6.71358e-07, -3.13811e-08, 5.28309e-10),
    6: (0.0, 3.10282e-05, -6.37579e-06, 9.60967e-07, -5.17969e-08, 9.91337e-10),
    13: (0.0, -1.16542e-04, -5.86821e-06, 1.27237e-06, -1.54113e-07, 0.0),
    15: (0.0, -3.29922e-04, 7.12583e-06, -1.35164e-06, 1.33919e-07, 0.0),
    20: (0.0, -3.005e-04, 2.34037e-05, -1.45128e-05, 1.92611e-06, 0.0),
    21: (0.0, -3.41301e-04, 6.74802e-05, -3.29495e-05, 3.53626e-06, 0.0),
    22: (0.0, -3.23229e-03, 3.54187e-04, -3.02748e-05, 1.57904e-06, -3.82727e-08),
    23: (0.0, -5.88641e-03, 5.07681e-04, -4.02984e-05, 1.96042e-06, -4.3783e-08),
}  # fmt: skip


def rows(d6, d11, d14, d19, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-63.201, 0.6, (1.90681, 21.2)),  # 1
        (23.245, 0.84, None),
        (0.0, 7.24, (1.84666, 23.8)),
        (0.0, 0.2, None),
        (12.736, 2.31, (1.80139, 45.4)),  # 5
        (-22.156, d6, None),
        (-44.307, 0.5, (1.90366, 31.3)),
        (7.549, 1.28, None),
        (-12.799, 0.5, (1.72916, 54.7)),
        (8.085, 1.23, (1.90681, 21.2)),  # 10
        (-937.0, d11, None),
        (0.0, 0.2, None),  # 12: stop
        (11.203, 0.92, (1.80892, 40.5)),
        (31.415, d14, None),
        (7.081, 1.23, (1.58313, 59.4)),  # 15
        (119.136, 1.16, None),
        (11.573, 0.5, (1.90366, 31.3)),
        (4.374, 1.88, (1.497, 81.6)),
        (-15.916, d19, None),
        (8.383, 0.9, (1.607, 27)),  # 20
        (4.642, d21, None),
        (9.112, 1.59, (1.53048, 55.7)),
        (10.062, 2.84, None),
        (0.0, 0.85, (1.51633, 64.2)),
        (0.0, d25, None),  # 25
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
