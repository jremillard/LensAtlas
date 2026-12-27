"""US8243183B2/example-5: zoom lens, 12 elements, 4.46 to 21.1 mm, f/3.5 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d6, d11, d14, d22, d24
    1: (4.46, 3.5, 44.25, 1.42, 7.67, 9.13, 2.7, 2.88),
    2: (10.56, 4.63, None, 7.59, 1.5, 6.48, 6.11, 2.1),
    3: (21.1, 6.0, None, 8.7, 0.4, 0.3, 12.29, 2.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -4.91695e-05, 1.64604e-06, -1.57695e-08, 0.0),
    6: (0.324, 1.02111e-04, 1.75139e-06, -5.13795e-09, 5.58263e-11),
    7: (0.0, -9.50335e-05, 7.06034e-06, 0.0, 0.0),
    8: (0.0, -2.9646e-04, 9.71749e-06, 0.0, 0.0),
    15: (0.0, -3.39331e-04, -4.21019e-06, 0.0, 0.0),
    16: (0.0, 4.34359e-04, -5.10616e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d14, d22, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (22.828, 0.6, (2.00069, 25.46)),  # 1
        (7.053, 3.55, None),
        (0.0, 8.0, (1.84666, 23.78)),
        (0.0, 0.2, None),
        (26.834, 3.3, (1.6779, 55.34)),  # 5
        (-10.609, d6, None),
        (-12.51, 0.48, (1.83481, 42.71)),
        (23.582, 0.3, None),
        (18.124, 1.41, (1.92286, 20.88)),
        (-24.393, 0.49, (1.883, 40.76)),  # 10
        (18.115, d11, None),
        (12.797, 0.82, (1.864, 40.58)),
        (13.339, 0.5, None),
        (0.0, d14, None),  # 14: stop
        (7.91, 3.1, (1.52542, 55.78)),  # 15
        (-17.311, 0.1, None),
        (24.101, 2.9, (1.497, 81.54)),
        (-6.224, 0.5, (1.67003, 47.23)),
        (-9.959, 0.3, None),
        (7.916, 2.0, (1.497, 81.54)),  # 20
        (-30.034, 0.48, (2.00069, 25.46)),
        (4.478, d22, None),
        (-26.362, 1.8, (1.84666, 23.78)),
        (-9.974, d24, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.38, None),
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
