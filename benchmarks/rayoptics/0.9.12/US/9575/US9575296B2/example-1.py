"""US9575296B2/example-1: zoom lens, 9 elements, 2.84 to 6.54 mm, f/1.24 to 1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d7, d8, d17
    1: (2.84, 1.24, 46.57, 16.6, 3.68, 2.68),
    2: (4.32, 1.46, 34.78, 8.22, 2.27, 4.09),
    3: (6.54, 1.79, 24.65, 3.97, 0.15, 6.21),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.686073, -3.0475e-04, -1.59282e-06, 2.20598e-07, -1.37235e-08),
    10: (-114.143, 2.71603e-04, 9.84372e-06, 7.07373e-08, -6.77491e-09),
    15: (1.61114, -3.13703e-04, 5.60899e-07, -5.19513e-07, 2.40838e-08),
}  # fmt: skip


def rows(d7, d8, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (17.569, 0.9, (2.001, 29.1)),  # 1
        (7.348, 7.15, None),
        (-21.372, 0.6, (1.83481, 42.7)),
        (201.467, 0.15, None),
        (38.561, 0.6, (1.713, 53.9)),  # 5
        (14.235, 2.7, (1.94595, 18)),
        (72.218, d7, None),
        (0.0, d8, None),  # 8: stop
        (11.292, 2.5, (1.58313, 59.4)),
        (-46.529, 0.15, None),  # 10
        (12.168, 4.1, (1.456, 90.3)),
        (-9.11, 0.15, None),
        (12.888, 0.6, (1.80809, 22.8)),
        (4.905, 1.34, None),
        (8.576, 3.12, (1.85135, 40.1)),  # 15
        (-6.839, 0.7, (1.6727, 32.1)),
        (9.737, d17, None),
        (0.0, 2.0, (1.52, 61.4)),
        (0.0, 0.5, None),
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
