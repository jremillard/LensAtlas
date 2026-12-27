"""US8049969B2/example-4: zoom lens, 9 elements, 4.53 to 30.44 mm, f/2.9 to 5.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d14, d16, d18
    1: (4.53, 2.9, 42.095, 27.24, 1.45, 2.1, 1.73),
    2: (14.96, 4.91, None, 5.62, 5.24, 7.14, 4.74),
    3: (30.44, 5.91, None, 1.75, 16.31, 11.17, 3.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.12592e-04, -4.30282e-06, 1.89043e-08, 0.0),
    2: (0.0, -1.37497e-04, 1.32943e-05, -2.00135e-07, -4.97722e-10),
    3: (0.0, -6.91922e-04, 5.32327e-06, -1.52923e-08, 0.0),
    4: (0.0, -6.3136e-04, 6.46909e-06, 0.0, 0.0),
    6: (0.0, -4.21342e-04, -2.71867e-06, -1.11765e-07, 0.0),
    7: (0.0, -2.53614e-05, -2.86488e-06, -6.13338e-08, 0.0),
    17: (0.0, -1.74846e-04, -9.02334e-07, 6.10496e-08, -1.95371e-09),
    18: (0.0, -1.0184e-04, -1.75332e-06, 8.58073e-08, -1.87037e-09),
}  # fmt: skip


def rows(d4, d14, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-133.36, 0.69, (1.76802, 49.24)),  # 1
        (7.192, 3.1, None),
        (8.307, 2.0, (2.00179, 19.31)),
        (10.18, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (8.477, 1.8, (1.51633, 64.14)),
        (-86.437, 0.05, None),
        (30.0, 2.17, (1.497, 81.54)),
        (-18.06, 0.05, None),
        (8.91, 2.29, (1.85135, 40.1)),  # 10
        (-372.951, 0.5, (2.0033, 28.27)),
        (5.2, 1.0, None),
        (19.292, 1.3, (1.497, 81.54)),
        (3373.312, d14, None),
        (-11.798, 0.74, (1.497, 81.54)),  # 15
        (-22.991, d16, None),
        (80.176, 2.8, (1.7859, 44.2)),
        (-17.341, d18, None),
        (0.0, 0.5, (1.53996, 59.45)),
        (0.0, 0.5, None),  # 20
        (0.0, 0.49, (1.51633, 64.14)),
        (0.0, 0.36, None),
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
