"""US10133042B2/data-5: zoom lens, 14 elements, 3.36 to 168 mm, f/1.8 to 5.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d19, d22
    1: (3.36, 1.8, 38.79, 0.8, 41.03, 4.83, 0.7),
    2: (45.82, 3.2, 3.75, 29.53, 8.09, 2.67, 7.06),
    3: (168.0, 5.4, 1.02, 35.92, 1.0, 9.73, 0.7),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (-0.146424, 0.0, -7.57898e-07, 2.90676e-08),
    16: (-0.940436, 3.75799e-05, -3.80078e-07, 1.13048e-08),
    17: (-248.207, -3.0865e-05, 9.95002e-07, 0.0),
    20: (2.35209, -1.94932e-04, -4.64176e-06, 0.0),
}  # fmt: skip


def rows(d7, d14, d19, d22):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (64.636, 1.25, (2.00069, 25.5)),  # 1
        (40.259, 5.01, (1.497, 81.5)),
        (391.301, 0.1, None),
        (42.66, 3.39, (1.59522, 67.7)),
        (240.889, 0.1, None),  # 5
        (37.683, 2.36, (1.59522, 67.7)),
        (73.692, d7, None),
        (209.196, 0.4, (1.88202, 37.2)),
        (6.229, 3.98, None),
        (-20.73, 0.4, (2.001, 29.1)),  # 10
        (56.873, 0.2, None),
        (15.713, 2.36, (1.95906, 17.5)),
        (-16.763, 0.4, (2.001, 29.1)),
        (58.806, d14, None),
        (0.0, 0.5, None),  # 15: stop
        (10.537, 4.49, (1.6935, 53.2)),
        (-62.242, 0.2, None),
        (11.382, 0.8, (2.001, 29.1)),
        (7.816, d19, None),
        (12.419, 2.74, (1.55332, 71.7)),  # 20
        (-11.222, 0.5, (1.92286, 18.9)),
        (-18.307, d22, None),
        (133.906, 0.5, (1.883, 40.8)),
        (9.17, 0.97, None),
        (0.0, 8.0, (1.90366, 31.3)),  # 25
        (0.0, 3.3, None),
        (11.299, 1.69, (1.54814, 45.8)),
        (-29.479, 4.3, None),
        (0.0, 1.44, (1.51633, 64.1)),
        (0.0, 0.5, None),  # 30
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
