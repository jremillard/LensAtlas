"""US8164674B2/example-1: zoom lens, 9 elements, 5.042 to 48.609 mm, f/2.91 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16, d20
    1: (5.04205, 2.9149, 40.35, 0.3, 13.56406, 2.15124, 3.41026, 0.38637),
    2: (15.62612, 5.05867, None, 7.89933, 6.42475, 12.52076, 1.38767, 0.41478),
    3: (48.6093, 6.0, None, 19.56758, 0.20022, 16.64146, 2.55974, 0.4293),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 7.1261e-06, -9.5994e-11, 2.8435e-10, -3.3886e-12, 0.0),
    4: (0.0, -2.2711e-04, 1.6054e-05, -7.9231e-07, 1.7115e-08, -1.463e-10),
    5: (0.0, 7.4976e-06, 1.9171e-05, -2.5872e-07, 1.4664e-09, -1.1648e-09),
    8: (0.0, -3.9092e-04, -4.5615e-06, -1.9641e-07, 1.1959e-08, 2.3141e-10),
    10: (0.0, -3.5333e-04, 2.1251e-05, 2.3517e-09, 7.4353e-07, -1.0754e-08),
    11: (0.0, 1.0797e-03, 6.3243e-05, -1.048e-07, 1.6437e-06, -4.0748e-08),
    15: (0.1753, 2.4585e-04, -4.0236e-06, -1.6021e-07, 0.0, 0.0),
    16: (-12.8225, 3.7539e-06, -1.4288e-05, 6.8251e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (38.7462, 3.878, (1.7432, 49.34)),  # 1
        (-30.5842, 0.1001, (1.63387, 23.38)),
        (-167.1523, d3, None),
        (331.7471, 0.8, (1.85135, 40.1)),
        (6.561, 2.7714, None),  # 5
        (-98.0412, 1.3706, (1.94595, 17.98)),
        (-14.2755, 0.7, (1.7432, 49.34)),
        (118.5805, d8, None),
        (0.0, 0.0, None),  # 9: stop
        (4.7451, 2.345, (1.59201, 67.02)),  # 10
        (-22.1177, 0.101, None),
        (6.4853, 1.6679, (1.497, 81.54)),
        (-6.8834, 0.572, (1.62004, 36.26)),
        (3.2387, d14, None),
        (21.9061, 2.945, (1.52542, 55.78)),  # 15
        (-13.2508, d16, None),
        (0.0, 0.4, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, d20, None),  # 20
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
