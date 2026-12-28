"""US9470904B2/example-4: zoom lens, 11 elements, 5.13 to 77.6 mm, f/3.58 to 6.07. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d21
    1: (5.13, 3.58, 37.82, 0.7, 22.68, 6.4, 5.8),
    2: (18.81, 4.72, 11.66, 14.39, 6.6, 4.99, 14.08),
    3: (77.6, 6.07, 2.83, 29.25, 1.39, 22.14, 6.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.0281482, -5.11671e-04, -1.41521e-05, 2.90395e-07, -4.05939e-08),
    14: (-10.8553, 8.96729e-05, -3.50338e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (44.452, 1.0, (1.85478, 24.8)),  # 1
        (28.34, 2.9, (1.497, 81.5)),
        (210.84, 0.2, None),
        (30.299, 2.2, (1.6968, 55.5)),
        (124.282, d5, None),  # 5
        (132.715, 0.65, (1.804, 46.6)),
        (6.602, 3.75, None),
        (-17.644, 0.5, (1.6968, 55.5)),
        (53.704, 0.2, None),
        (15.107, 1.25, (1.95906, 17.5)),  # 10
        (45.209, d11, None),
        (0.0, 0.46, None),  # 12: stop
        (5.519, 2.2, (1.55332, 71.7)),
        (-24.286, 0.6, None),
        (14.548, 0.7, (1.8061, 33.3)),  # 15
        (4.81, 0.46, None),
        (7.779, 1.4, (1.48749, 70.2)),
        (17.634, d18, None),
        (18.2, 1.85, (1.7725, 49.6)),
        (-37.698, 0.5, (1.80518, 25.4)),  # 20
        (108.654, d21, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 1.0, None),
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
