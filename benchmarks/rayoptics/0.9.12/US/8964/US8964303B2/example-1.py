"""US8964303B2/example-1: zoom lens, 10 elements, 2.89 to 91.57 mm, f/1.85 to 4.5. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d18
    1: (2.89, 1.85, 31.37, 0.5, 26.95, 7.85, 7.28),
    2: (25.27, 3.97, 3.64, 20.28, 7.17, 2.9, 12.23),
    3: (91.57, 4.5, 1.01, 25.22, 2.23, 12.59, 2.54),
}

ASPHERES = {  # surface: K, A4
    15: (-7.42118, 1.23507e-04),
}  # fmt: skip


def rows(d5, d11, d15, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (44.94, 1.05, (1.84666, 23.9)),  # 1
        (23.862, 4.3, (1.60311, 60.6)),
        (-473.951, 0.17, None),
        (22.08, 2.4, (1.713, 53.9)),
        (51.21, d5, None),  # 5
        (24.701, 0.6, (1.804, 46.6)),
        (4.65, 3.2, None),
        (-21.24, 0.6, (1.804, 46.6)),
        (11.919, 0.55, None),
        (9.756, 1.45, (1.95906, 17.5)),  # 10
        (27.784, d11, None),
        (0.0, 0.9, None),  # 12: stop
        (12.152, 0.6, (1.95906, 17.5)),
        (9.697, 2.35, (1.58313, 59.4)),
        (-39.554, d15, None),  # 15
        (9.358, 0.6, (1.90366, 31.3)),
        (5.83, 2.52, (1.48749, 70.2)),
        (-17.932, d18, None),
        (0.0, 1.63, (1.51633, 64.1)),
        (0.0, 1.0, None),  # 20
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
