"""US7764444B2/example-9: zoom lens, 5 elements, 5.77 to 22.2 mm, f/3.04 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (5.77, 3.04, 38.185, 20.24, 3.81, 3.2),
    2: (11.0, 4.05, None, 8.65, 2.2, 8.85),
    3: (22.2, 6.0, None, 1.4, 16.16, 3.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.07, 1.04782e-04, -9.4246e-07, -2.19062e-08, -1.45852e-10),
    6: (-0.344, 2.04765e-04, 1.98087e-05, -6.19156e-07, -4.4294e-10),
    9: (0.0, 2.52512e-03, 1.8733e-04, -6.26204e-06, 3.08865e-06),
    11: (0.0, 5.64501e-05, -1.07705e-05, 7.149e-07, 0.0),
    12: (0.0, 2.86668e-04, -8.42968e-05, 7.45066e-06, -2.2348e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-33.484, 0.5, (1.834, 37.16)),  # 1
        (5.595, 1.42, None),
        (11.01, 2.0, (2.00069, 25.46)),
        (107.688, d4, None),
        (0.0, -0.51, None),  # 5: stop
        (4.3, 4.19, (1.53113, 55.3)),
        (-9.02, 0.1, None),
        (-14.233, 0.7, (1.84666, 23.78)),
        (17.259, 0.46, None),
        (0.0, d10, None),  # 10
        (50.115, 2.44, (1.53113, 55.3)),
        (29.672, d12, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 15
        (0.0, 0.45, None),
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
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
