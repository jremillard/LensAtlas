"""US8248704B2/embodiment-1: zoom lens, 14 elements, 1 to 58.43 mm, f/2.02 to 5.27. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d20
    1: (1.0, 2.02, 32.43, 0.48, 14.56, 0.39, 4.23),
    2: (12.06, 2.72, 3.02, 11.32, 3.73, 3.82, 0.8),
    3: (58.43, 5.27, 0.62, 14.02, 1.02, 0.61, 4.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-1.59564, -7.3901e-04, 1.33976e-04, -4.30989e-05, 4.35545e-06),
    14: (-1.97071, -5.89834e-04, -5.77593e-06, -5.8249e-06, 0.0),
    20: (-18.6048, -2.82783e-04, -3.50267e-04, 2.08345e-05, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (21.815, 0.58, (1.84666, 23.8)),  # 1
        (12.127, 2.03, (1.497, 81.5)),
        (-220.967, 0.08, None),
        (12.445, 1.46, (1.804, 46.6)),
        (37.656, d5, None),  # 5
        (12.67, 0.28, (1.883, 40.8)),
        (1.787, 0.86, None),
        (-3.096, 0.28, (1.883, 40.8)),
        (10.475, 0.08, None),
        (5.947, 0.75, (1.92286, 18.9)),  # 10
        (-12.992, d11, None),
        (0.0, 0.24, None),  # 12: stop
        (8.591, 1.28, (1.58313, 59.4)),
        (-6.285, 0.09, None),
        (12.198, 1.08, (1.53927, 64.7)),  # 15
        (-3.745, 0.28, (1.84666, 23.8)),
        (-7.19, d17, None),
        (-5.797, 0.67, (1.62987, 30.5)),
        (-3.046, 0.39, (1.58313, 59.4)),
        (9.509, d20, None),  # 20
        (13.123, 0.6, (1.48749, 70.2)),
        (-9.36, 0.08, None),
        (4.237, 0.33, (1.84666, 23.8)),
        (2.347, 0.2, None),
        (3.68, 0.68, (1.6968, 55.5)),  # 25
        (-25.645, 1.1, None),
        (0.0, 1.04, (1.51633, 64.2)),
        (0.0, 1.02, None),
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
