"""US8031410B2/example-5: zoom lens, 7 elements, 4.49 to 21.56 mm, f/2.49 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (4.49, 2.49, 45.405, 20.19, 3.13, 3.27),
    2: (9.8, 3.57, None, 7.37, 9.32, 3.1),
    3: (21.56, 6.0, None, 1.5, 22.49, 2.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.99446e-05, -9.63628e-07, 2.04237e-10, 0.0),
    2: (-3.135, 5.89117e-04, 8.42873e-06, -2.01401e-07, 4.25352e-10),
    3: (0.0, -6.52342e-04, 2.15344e-05, -2.39305e-07, 0.0),
    4: (0.0, -4.06555e-04, 1.37777e-05, -1.79159e-07, 0.0),
    6: (0.182, -4.09857e-04, 7.08265e-05, -9.43953e-06, 7.546e-07),
    7: (0.0, 2.84443e-04, 9.4519e-05, -1.26285e-05, 1.16903e-06),
    14: (0.0, 4.4709e-04, -1.15034e-05, 1.76973e-07, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-52.328, 0.7, (1.85135, 40.1)),  # 1
        (6.292, 1.8, None),
        (11.208, 1.9, (2.0196, 21.5)),
        (32.675, d4, None),
        (0.0, 0.3, None),  # 5: stop
        (5.848, 1.8, (1.6779, 50.72)),
        (-116.074, 0.3, None),
        (8.654, 1.75, (1.7725, 49.6)),
        (-10.43, 0.6, (1.90366, 31.32)),
        (4.37, 0.8, None),  # 10
        (14.178, 1.1, (1.531, 55.6)),
        (-58.55, d12, None),
        (73.671, 1.8, (1.85135, 40.1)),
        (-20.517, d14, None),
        (0.0, 0.4, (1.51633, 64.14)),  # 15
        (0.0, 0.4, None),
        (0.0, 0.4, (1.517, 64.2)),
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
