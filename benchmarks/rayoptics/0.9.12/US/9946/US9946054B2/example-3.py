"""US9946054B2/example-3: zoom lens, 15 elements, 3.69 to 259 mm, f/3.3 to 6.9. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d15, d22, d25, d28
    1: (3.69, 3.3, 38.45, 0.65, 44.87, 5.04, 2.12, 4.99, 9.0),
    2: (30.91, 5.7, 7.14, 47.56, 5.4, 5.94, 13.04, 13.43, 15.15),
    3: (259.0, 6.9, 0.86, 76.12, 0.62, 0.46, 22.37, 22.37, 5.28),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, -3.46811e-05, -1.80893e-06, -9.81749e-09),
    17: (0.0, 7.91618e-05, -2.38849e-06, 0.0),
}  # fmt: skip


def rows(d6, d14, d15, d22, d25, d28):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (109.566, 1.5, (1.91082, 35.3)),  # 1
        (63.355, 0.95, None),
        (78.055, 4.2, (1.497, 81.5)),
        (-323.701, 0.05, None),
        (46.999, 4.95, (1.43875, 94.9)),  # 5
        (474.045, d6, None),
        (-183.661, 0.69, (1.83481, 42.7)),
        (9.222, 3.7, None),
        (-42.014, 0.55, (1.804, 46.6)),
        (119.053, 1.67, None),  # 10
        (-17.906, 0.55, (1.83481, 42.7)),
        (-50.713, 0.05, None),
        (41.805, 1.71, (1.95906, 17.5)),
        (-61.232, d14, None),
        (0.0, d15, None),  # 15: stop
        (10.412, 2.76, (1.55332, 71.7)),
        (-281.013, 2.23, None),
        (28.652, 0.5, (1.7725, 49.6)),
        (9.941, 0.45, None),
        (12.685, 0.5, (1.80518, 25.4)),  # 20
        (9.079, 3.68, (1.497, 81.5)),
        (-21.396, d22, None),
        (-87.387, 0.35, (1.7725, 49.6)),
        (11.174, 1.25, (1.6727, 32.1)),
        (47.322, d25, None),  # 25
        (23.524, 2.8, (1.7432, 49.3)),
        (-21.546, 0.46, (1.95906, 17.5)),
        (-44.702, d28, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 1.4, None),  # 30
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
