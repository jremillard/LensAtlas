"""US10338359B2/data-3: zoom lens, 14 elements, 4.07 to 159.31 mm, f/1.65 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d15, d17, d23, d25
    1: (4.07, 1.65, 38.5, 0.52, 30.3, 5.39, 2.86, 4.36, 1.97),
    2: (39.62, 3.0, 4.55, 24.77, 6.06, 2.84, 0.89, 7.67, 3.18),
    3: (159.31, 4.9, 1.15, 30.09, 0.73, 0.49, 0.81, 1.89, 11.38),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-0.831665, 2.3125e-05, 4.40949e-07, 4.80355e-09),
    17: (0.0, 1.20953e-04, 1.80874e-07, 0.0),
    22: (-0.37381, -1.01992e-04, -4.01433e-07, -4.16124e-08),
    23: (0.0, 2.29459e-04, -8.56894e-07, 0.0),
}  # fmt: skip


def rows(d7, d14, d15, d17, d23, d25):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (52.639, 1.4, (2.00069, 25.5)),  # 1
        (35.816, 5.41, (1.497, 81.5)),
        (201.153, 0.15, None),
        (41.082, 2.91, (1.59522, 67.7)),
        (123.708, 0.1, None),  # 5
        (30.7, 3.09, (1.59522, 67.7)),
        (71.843, d7, None),
        (41.302, 0.65, (2.001, 29.1)),
        (6.713, 4.82, None),
        (-30.942, 2.01, (1.95906, 17.5)),  # 10
        (-11.476, 0.45, (1.91082, 35.3)),
        (25.266, 0.16, None),
        (15.297, 1.52, (1.95906, 17.5)),
        (61.954, d14, None),
        (0.0, d15, None),  # 15: stop
        (12.972, 3.46, (1.6935, 53.2)),
        (-29.43, d17, None),
        (1359.11, 0.5, (2.00069, 25.5)),
        (12.092, 0.1, None),
        (8.803, 1.46, (1.497, 81.5)),  # 20
        (12.758, 2.05, None),
        (10.101, 2.71, (1.55332, 71.7)),
        (-14.182, d23, None),
        (-108.793, 0.4, (1.95375, 32.3)),
        (7.392, d25, None),  # 25
        (20.768, 1.99, (1.80518, 25.4)),
        (-16.752, 2.28, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
