"""US8964303B2/example-2: zoom lens, 10 elements, 2.78 to 91.52 mm, f/1.85 to 4.5. RayOptics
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
    1: (2.78, 1.85, 33.61, 0.82, 26.7, 8.02, 7.01),
    2: (27.9, 4.02, 3.23, 21.03, 6.49, 2.56, 12.47),
    3: (91.52, 4.5, 0.99, 25.46, 2.05, 11.75, 3.28),
}

ASPHERES = {  # surface: K, A4
    15: (-1.41708, 1.59187e-04),
}  # fmt: skip


def rows(d5, d11, d15, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (44.286, 1.04, (1.84666, 23.8)),  # 1
        (24.271, 4.28, (1.59282, 68.6)),
        (-520.751, 0.17, None),
        (22.2, 2.35, (1.72, 50.2)),
        (52.927, d5, None),  # 5
        (69.186, 0.6, (1.883, 40.8)),
        (4.883, 2.97, None),
        (-19.056, 0.62, (1.83481, 42.7)),
        (13.765, 0.17, None),
        (10.172, 1.65, (1.95906, 17.5)),  # 10
        (62.913, d11, None),
        (0.0, 0.75, None),  # 12: stop
        (11.903, 1.32, (2.10205, 16.8)),
        (9.765, 2.27, (1.55332, 71.7)),
        (-33.145, d15, None),  # 15
        (9.123, 0.6, (1.91082, 35.3)),
        (5.803, 2.6, (1.497, 81.5)),
        (-18.83, d18, None),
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
