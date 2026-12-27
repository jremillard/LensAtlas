"""US8537268B2/embodiment-6: zoom lens, 8 elements, 5.273 to 12.369 mm, f/2.07 to 2.9. RayOptics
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
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d4, d7, d13, d15, d17
    1: (5.2727, 2.07103, 45.5554, 20.7225, 4.5957, 4.3931, 3.9273, 0.888766),
    2: (8.0468, 2.41838, None, 9.146, 4.1208, 6.0927, 5.2222, 0.883025),
    3: (12.3694, 2.90068, None, 1.5, 3.0, 8.1267, 7.8234, 0.866163),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-2.40127, 5.54711e-04, -4.64573e-06, 4.83662e-08, -2.33204e-10, 0.0),
    5: (2.31293, -2.7354e-04, -8.7099e-06, 1.94308e-07, -1.17334e-08, 0.0),
    9: (-0.0827368, -2.29106e-04, 6.74133e-06, -6.43867e-07, 1.93663e-08, 0.0),
    15: (0.0, 5.37389e-05, 1.2063e-05, -1.48221e-06, 7.5942e-08, -1.4695e-09),
}  # fmt: skip


def rows(d4, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (180.0, 2.255, (1.68966, 53)),  # 1
        (7.307, 4.745, None),
        (14.169, 2.2, (1.92286, 20.9)),
        (19.406, d4, None),
        (10.553, 1.962, (1.8047, 41)),  # 5
        (-52.0, 0.5, (1.8061, 33.3)),
        (13.373, d7, None),
        (0.0, 0.3, None),  # 8: stop
        (10.541, 2.65, (1.68863, 52.8)),
        (-54.85, 0.423, None),  # 10
        (12.818, 1.527, (1.83481, 42.7)),
        (-16.25, 0.4, (1.72825, 28.3)),
        (6.375, d13, None),
        (12.673, 2.4, (1.58332, 59.1)),
        (113.049, d15, None),  # 15
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d17, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
