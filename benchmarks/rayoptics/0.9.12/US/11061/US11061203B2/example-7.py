"""US11061203B2/example-7: zoom lens, 11 elements, 12.06 to 48.26 mm, f/1.75 to 4.2. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17, d22
    1: (12.06, 1.75, 41.7, 49.34, 0.92, 1.58, 11.44),
    2: (23.8, 2.8, 24.31, 27.44, 5.94, 28.29, 1.61),
    3: (48.26, 4.2, 12.56, 5.54, 14.83, 41.91, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -1.30185e-05, 3.9668e-08, -2.2532e-10, 6.55663e-13, 5.58643e-15),
    9: (0.0, 2.67549e-06, 2.76907e-08, 1.16606e-10, -1.77003e-12, 1.27104e-14),
}  # fmt: skip


def rows(d6, d15, d17, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (191.892, 2.0, (1.83481, 42.7)),  # 1
        (21.122, 11.88, None),
        (-48.942, 1.5, (1.48749, 70.2)),
        (176.773, 2.0, None),
        (63.664, 2.68, (1.89286, 20.4)),  # 5
        (243.745, d6, None),
        (0.0, 2.11, None),  # 7: stop
        (45.281, 5.16, (1.58313, 59.4)),
        (-72.2, 3.0, None),
        (22.298, 6.06, (1.497, 81.5)),  # 10
        (-65.669, 2.28, None),
        (68.647, 0.9, (1.90366, 31.3)),
        (17.579, 2.45, None),
        (39.276, 3.3, (1.497, 81.5)),
        (-36.706, d15, None),  # 15
        (-50.271, 0.8, (1.497, 81.5)),
        (27.179, d17, None),
        (27.447, 6.09, (1.83481, 42.7)),
        (-75.046, 1.2, (1.68893, 31.1)),
        (21.558, 2.04, None),  # 20
        (34.199, 4.14, (1.497, 81.5)),
        (-85.407, d22, None),
        (0.0, 1.2, (1.51633, 64.1)),
        (0.0, 4.35, None),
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
