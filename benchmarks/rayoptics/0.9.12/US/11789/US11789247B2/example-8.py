"""US11789247B2/example-8: zoom lens, 11 elements, 6 to 17.7 mm, f/2.88 to 4.63. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d8, d9, d16, d18, d20
    1: (6.0, 2.88, 47.2, 14.37, 1.36, 2.01, 1.44, 1.6),
    2: (9.6, 3.55, 37.83, 7.35, 1.06, 3.97, 4.26, 2.15),
    3: (17.7, 4.63, 24.03, 1.98, 1.0, 8.32, 11.65, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 1.30686e-03, -3.6648e-05, 8.27749e-07, -1.0926e-08, 7.3886e-11, -1.90474e-13),
    4: (0.0, 1.38307e-03, -2.83353e-05, 1.12519e-07, 2.11604e-08, -5.74648e-10, 4.59013e-12),
    10: (0.0, -6.61407e-05, -9.98056e-07, 1.80942e-07, -1.0807e-08, 3.01433e-10, 0.0),
    11: (0.0, 2.13642e-04, -1.85325e-06, 1.94407e-07, -1.1486e-08, 3.45297e-10, 0.0),
    18: (0.0, 1.95983e-04, -1.36279e-05, 2.57844e-06, -2.99184e-07, 1.72626e-08, -3.88621e-10),
    21: (0.0, 9.58672e-06, -2.78386e-07, 5.96411e-10, -2.30074e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d9, d16, d18, d20):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (17.097, 0.9, (2.001, 29.1)),  # 1
        (8.532, 2.01, None),
        (33.98, 0.85, (1.61881, 63.9)),
        (10.566, 4.87, None),
        (-16.476, 0.55, (1.59282, 68.6)),  # 5
        (62.14, 0.1, None),
        (23.195, 1.89, (1.89286, 20.4)),
        (-226.162, d8, None),
        (0.0, d9, None),  # 9: stop
        (8.168, 2.69, (1.83441, 37.3)),  # 10
        (-30.91, 0.73, None),
        (-39.24, 0.5, (1.7552, 27.5)),
        (23.586, 0.37, None),
        (21.518, 0.45, (2.0033, 28.3)),
        (5.299, 4.34, (1.53775, 74.7)),  # 15
        (-11.873, d16, None),
        (-37.146, 0.5, (1.62263, 58.2)),
        (28.833, d18, None),
        (119.94, 2.76, (1.497, 81.5)),
        (-20.643, d20, None),  # 20
        (-84.339, 1.12, (1.5316, 55.8)),
        (-36.553, 4.43, None),
        (0.0, 0.59, (1.51633, 64.1)),
        (0.0, 0.71, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 25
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
