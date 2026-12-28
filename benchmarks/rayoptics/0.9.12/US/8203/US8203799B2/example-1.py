"""US8203799B2/example-1: zoom lens, 6 elements, 6.308 to 17.688 mm, f/3.07 to 5.8. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11
    1: (6.30809, 3.0661, 33.9, 8.7843, 2.8732, 2.1592),
    2: (9.87135, 4.0008, 20.7, 4.19463, 5.89577, 1.9891),
    3: (17.68758, 5.797, 12.0, 0.3, 11.90696, 2.00744),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-1.0, -1.8269e-03, 6.1109e-05, -9.3256e-07),
    4: (-1.349, -2.1941e-03, 9.945e-05, -2.0299e-06),
    5: (-2.0914, 5.599e-03, -9.2419e-05, 1.9178e-04),
    6: (-1.0, 6.3593e-03, -4.5597e-04, 3.7058e-04),
    8: (0.0, -2.3424e-03, 0.0, 0.0),
    9: (-0.9339, -1.5504e-03, 1.0578e-03, -2.0001e-04),
    11: (-5.265, -7.0517e-04, 7.4408e-06, 0.0),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (75.5728, 0.658, (1.53071, 55.69)),  # 1
        (11.1442, 0.35, (1.63494, 23.22)),
        (17.0, 0.5626, (1.53071, 55.69)),
        (7.3557, d4, None),
        (4.1406, 1.2, (1.85135, 40.1)),  # 5
        (-52.5261, 0.1, None),
        (0.0, 0.2, None),  # 7: stop
        (5.4685, 1.2, (2.10223, 16.77)),
        (2.4859, d9, None),
        (7677.9947, 2.1, (1.7432, 49.34)),  # 10
        (-7.2342, d11, None),
        (0.0, 0.3, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.40032, None),  # 15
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
