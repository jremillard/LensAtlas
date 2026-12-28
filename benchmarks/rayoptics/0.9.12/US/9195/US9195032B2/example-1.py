"""US9195032B2/example-1: zoom lens, 8 elements, 4.7 to 18.06 mm, f/2.05 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (4.7, 2.05, 41.39, 18.2, 3.95, 2.78, 1.47),
    2: (9.12, 3.24, 24.2, 10.25, 1.21, 14.18, 0.74),
    3: (18.06, 4.8, 12.43, 1.1, 3.45, 21.33, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.58944e-04, 3.91965e-06, -7.18057e-08, 4.25832e-10),
    2: (-0.263, -4.46951e-04, 2.60829e-06, -9.25769e-08, 0.0),
    8: (-0.011, -6.45266e-05, 1.49707e-07, 9.85869e-09, 0.0),
    9: (0.0, 1.48007e-04, 1.88272e-07, 2.47339e-08, 0.0),
    18: (0.0, 2.04507e-03, -5.5076e-05, 7.16731e-07, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-43.526, 0.7, (1.8061, 40.92)),  # 1
        (7.498, 2.23, None),
        (0.0, 9.8, (1.83481, 42.71)),
        (0.0, 0.2, None),
        (27.031, 1.45, (1.92286, 18.9)),  # 5
        (81.054, d6, None),
        (0.0, 0.5, None),  # 7: stop
        (9.321, 3.5, (1.7432, 49.34)),
        (-98.055, 0.2, None),
        (9.334, 2.22, (1.48749, 70.23)),  # 10
        (46.784, 0.5, (1.80518, 25.42)),
        (6.043, 0.84, None),
        (14.563, 1.46, (1.497, 81.54)),
        (-23.024, d14, None),
        (22.137, 0.7, (1.51633, 64.14)),  # 15
        (7.708, d16, None),
        (38.89, 1.94, (1.58313, 59.38)),
        (-8.453, d18, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),  # 20
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
