"""US7589908B2/example-6: zoom lens, 11 elements, 3.7 to 60 mm, f/1.85 to 3. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d21
    1: (3.7, 1.85, 35.09, 0.65, 20.33, 3.03, 4.65),
    2: (16.57, 2.7, 9.19, 13.31, 4.67, 2.68, 9.18),
    3: (60.0, 3.0, 2.56, 21.57, 0.71, 9.79, 1.99),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0138117, -1.66276e-04, 9.47481e-07, -9.38919e-08),
    13: (-6.38981, 1.94512e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.284, 1.1, (1.84666, 23.9)),  # 1
        (21.289, 4.6, (1.48749, 70.2)),
        (-2362.697, 0.15, None),
        (21.472, 2.6, (1.62299, 58.2)),
        (80.353, d5, None),  # 5
        (80.089, 0.7, (1.83481, 42.7)),
        (5.841, 2.9, None),
        (-35.147, 0.6, (1.6968, 55.5)),
        (10.825, 0.6, None),
        (9.712, 1.4, (1.94595, 18)),  # 10
        (23.307, d11, None),
        (8.079, 2.3, (1.48749, 70.2)),
        (-45.307, 1.3, None),
        (0.0, 2.2, None),  # 14: stop
        (-73.979, 0.6, (1.80518, 25.4)),  # 15
        (10.851, 0.2, None),
        (18.493, 1.6, (1.7725, 49.6)),
        (-17.273, d18, None),
        (13.406, 1.75, (1.6968, 55.5)),
        (-31.321, 0.55, (1.84666, 23.9)),  # 20
        (-177.88, d21, None),
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, 1.7, None),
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
