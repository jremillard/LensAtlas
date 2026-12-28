"""US7692872B2/example-5: zoom lens, 9 elements, 5.2 to 49.2 mm, f/3.44 to 6.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d4, d9, d15, d17
    1: (5.2, 3.44, 41.255, 0.44, 15.34, 3.33, 4.44),
    2: (8.88, 4.27, 24.255, 4.59, 10.82, 7.47, 4.04),
    3: (15.94, 4.42, 13.825, 9.75, 7.53, 12.37, 3.43),
    4: (28.17, 5.41, 8.02, 13.95, 4.36, 17.57, 3.6),
    5: (49.2, 6.02, 4.64, 18.8, 1.43, 20.19, 3.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.96819e-05, 1.43089e-06, 3.64293e-09, -3.98658e-11),
    6: (0.872, -1.23406e-04, -1.07153e-06, -2.49932e-07, -2.37832e-09),
    9: (0.0, -3.30543e-04, 5.07824e-07, 6.33144e-08, -1.16455e-08),
    11: (0.0, -6.9633e-04, 3.0905e-07, -3.39759e-07, 1.87064e-07),
    12: (0.0, 5.88288e-04, 7.94116e-06, -3.06457e-07, 2.97377e-07),
    17: (0.0, 8.77117e-05, -2.24876e-06, 1.41726e-08, 1.66976e-09),
}  # fmt: skip


def rows(d4, d9, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.7, 0.8, (1.92286, 18.9)),  # 1
        (18.29, 0.29, None),
        (20.285, 2.5, (1.9, 52.64)),
        (123.654, d4, None),
        (-274063.885, 0.8, (1.83481, 42.71)),  # 5
        (7.054, 2.62, None),
        (-120.042, 2.07, (1.94595, 17.98)),
        (-13.569, 0.8, (1.83481, 42.71)),
        (98.727, d9, None),
        (0.0, 0.3, None),  # 10: stop
        (5.374, 2.31, (1.497, 81.54)),
        (-13.893, 0.1, None),
        (6.596, 1.51, (1.7725, 49.6)),
        (8.76, 0.8, (2.00068, 25.47)),
        (3.811, d15, None),  # 15
        (528.073, 2.67, (1.64, 60.08)),
        (-10.93, d17, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 20
        (0.0, 0.4, None),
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
