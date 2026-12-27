"""US7859765B2/example-9: zoom lens, 8 elements, 6.46 to 18.7 mm, f/3.37 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d9, d15, d17
    1: (6.46, 3.37, 34.025, 0.4, 12.29, 10.2, 1.01),
    2: (10.9, 4.36, None, 3.66, 4.78, 10.73, 4.73),
    3: (18.7, 6.0, None, 0.99, 0.6, 11.34, 10.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.024, 1.70072e-04, 5.04323e-06, 1.47597e-07, -1.76747e-09),
    5: (0.0, 3.90268e-04, -9.13537e-06, 1.67246e-06, 0.0),
    6: (0.0, 2.39852e-04, -1.57725e-05, 1.97072e-06, 0.0),
    9: (0.0, -6.51307e-05, 1.28635e-05, -1.34323e-06, 5.12631e-08),
    11: (0.0, 1.4169e-04, 2.43034e-06, 6.60052e-07, 0.0),
    12: (0.0, 7.51383e-04, -4.90855e-06, 3.96495e-06, -8.30497e-08),
    16: (0.0, 3.49376e-04, 3.80029e-07, 1.98719e-06, -5.63213e-08),
}  # fmt: skip


def rows(d6, d9, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.7, (1.90366, 31.32)),  # 1
        (9.671, 1.3, None),
        (0.0, 6.1, (1.883, 40.8)),
        (0.0, 0.2, None),
        (49.879, 1.5, (1.80139, 45.45)),  # 5
        (-19.966, d6, None),
        (-17.951, 0.8, (1.883, 40.76)),
        (8.378, 1.54, (1.82114, 24.06)),
        (-305.609, d9, None),
        (0.0, -0.5, None),  # 10: stop
        (6.506, 2.3, (1.883, 40.8)),
        (8.0, 1.0, None),
        (16.763, 2.5, (1.60738, 56.81)),
        (-5.076, 0.6, (1.92286, 20.88)),
        (-9.625, d15, None),  # 15
        (-4.863, 1.0, (1.497, 81.54)),
        (-7.0, d17, None),
        (0.0, 0.5, (1.53996, 59.45)),
        (0.0, 0.27, None),
        (0.0, 0.4, (1.51633, 64.14)),  # 20
        (0.0, 0.31, None),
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
