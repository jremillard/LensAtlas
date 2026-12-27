"""US7907349B2/example-3: zoom lens, 10 elements, 5.1 to 48.87 mm, f/3.28 to 6.15. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16
    1: (5.1, 3.28, 40.985, 0.3, 16.97, 5.81, 2.71),
    2: (15.8, 5.11, None, 9.45, 8.5, 15.6, 2.4),
    3: (48.87, 6.15, None, 18.95, 1.9, 21.34, 3.57),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.02923e-05, -7.65535e-09, -3.7668e-11, 1.18482e-13, 0.0),
    4: (0.0, -4.67586e-04, 8.42186e-06, -4.77011e-08, -1.45532e-10, 3.01974e-12),
    5: (0.0, -5.90182e-04, -1.81768e-05, 1.29897e-06, -7.86655e-08, 1.18153e-09),
    8: (0.0, -2.79496e-04, -6.29157e-07, -3.19088e-07, 2.12719e-08, -5.57928e-10),
    10: (0.0, 8.26977e-05, -4.14285e-06, 9.03688e-06, -8.61447e-07, 5.45347e-08),
    11: (0.0, 1.14367e-03, 1.37227e-05, 1.20181e-05, -8.74882e-07, 8.10614e-08),
    17: (0.0, -6.75878e-04, 3.47904e-05, -3.62323e-06, 6.43945e-08, 0.0),
    18: (0.0, 1.33179e-03, -1.05913e-04, 8.70045e-08, 3.74188e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.311, 1.0, (1.92286, 20.88)),  # 1
        (18.484, 3.9, (1.59201, 67.02)),
        (-94.596, d3, None),
        (6068.015, 0.8, (1.85135, 40.1)),
        (5.384, 3.1, None),  # 5
        (-40.473, 1.72, (1.94595, 17.98)),
        (-11.691, 0.7, (1.864, 40.58)),
        (-35.085, d8, None),
        (0.0, 0.0, None),  # 9: stop
        (5.344, 2.66, (1.58313, 59.46)),  # 10
        (-36.178, 0.1, None),
        (7.608, 1.76, (1.497, 81.54)),
        (-6.207, 0.5, (1.60342, 38.03)),
        (4.052, d14, None),
        (18.403, 2.71, (1.497, 81.54)),  # 15
        (-18.642, d16, None),
        (46.247, 1.2, (1.497, 81.54)),
        (-37.893, 0.3, None),
        (0.0, 0.4, (1.51633, 64.14)),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
