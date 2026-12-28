"""US8976228B2/example-1: zoom lens, 11 elements, 15.4 to 58.99 mm, f/2.88 to 5.94. RayOptics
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
    1: (15.4, 2.88, 33.87, 1.1, 20.81, 0.5, 11.23, 5.41),
    2: (29.4, 4.58, 21.48, 4.57, 8.26, 2.79, 20.69, 4.99),
    3: (58.99, 5.94, 11.26, 18.67, 0.73, 0.81, 33.63, 5.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-8845.56, 8.00299e-06, -3.16834e-08, -5.90488e-11, 0.0),
    8: (0.232817, -3.41924e-06, 1.27878e-07, -1.02659e-09, 1.45962e-12),
    13: (-0.000285206, -2.69579e-05, -2.39976e-07, 5.1141e-09, -6.28897e-11),
    14: (-328.791, 8.60496e-06, -8.10877e-08, 7.39234e-10, 0.0),
    23: (-1.09602, -1.03709e-05, -4.05485e-08, 3.58272e-10, -7.4189e-13),
}  # fmt: skip


def rows(d6, d12, d20, d21, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (218.267, 1.7, (1.84666, 23.9)),  # 1
        (78.618, 0.34, None),
        (91.879, 2.4, (1.6968, 55.5)),
        (695.796, 0.15, None),
        (45.705, 2.8, (1.7725, 49.6)),  # 5
        (240.673, d6, None),
        (500.72, 1.3, (1.85135, 40.1)),
        (14.331, 5.29, None),
        (-74.641, 1.0, (1.7725, 49.6)),
        (54.944, 0.15, None),  # 10
        (22.877, 2.2, (1.92286, 18.9)),
        (66.178, d12, None),
        (14.293, 2.45, (1.84954, 40.1)),
        (195.351, 0.15, None),
        (11.741, 3.7, (1.7725, 49.6)),  # 15
        (-100.967, 0.5, (1.80518, 25.4)),
        (7.091, 1.4, None),
        (-177.768, 1.7, (1.48749, 70.2)),
        (-30.778, 1.0, None),
        (0.0, d20, None),  # 20: stop
        (0.0, d21, None),
        (428.83, 4.4, (1.6935, 53.2)),
        (-34.989, d23, None),
        (0.0, 1.56, (1.51633, 64.1)),
        (0.0, 1.78, None),  # 25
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
