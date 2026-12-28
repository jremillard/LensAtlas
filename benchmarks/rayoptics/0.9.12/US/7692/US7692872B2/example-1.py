"""US7692872B2/example-1: zoom lens, 9 elements, 5.13 to 49.07 mm, f/3.4 to 5.98. RayOptics 0.9.12.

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
    1: (5.13, 3.4, 41.135, 0.44, 15.34, 3.33, 4.45),
    2: (8.78, 4.24, 24.18, 4.59, 10.82, 7.48, 4.03),
    3: (15.8, 4.38, 13.71, 9.75, 7.53, 12.39, 3.43),
    4: (27.99, 5.37, 7.915, 13.95, 4.36, 17.59, 3.59),
    5: (49.07, 5.98, 4.555, 18.8, 1.43, 20.23, 3.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -4.84837e-05, 1.75124e-06, 8.67014e-10, -5.50599e-11),
    6: (0.872, -1.23406e-04, -1.07153e-06, -2.49932e-07, -2.37832e-09),
    9: (0.0, -3.30543e-04, 5.07824e-07, 6.33144e-08, -1.16455e-08),
    11: (0.0, -6.97366e-04, -1.98689e-07, -5.74122e-07, 2.10931e-07),
    12: (0.0, 5.88288e-04, 7.94116e-06, -3.06457e-07, 2.97377e-07),
    17: (0.0, 9.09058e-05, -1.34306e-06, 2.8353e-08, 0.0),
}  # fmt: skip


def rows(d4, d9, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.7, 0.8, (1.92286, 18.9)),  # 1
        (18.29, 0.29, None),
        (20.285, 2.68, (1.83215, 52.64)),
        (224.814, d4, None),
        (-274063.885, 0.8, (1.83481, 42.71)),  # 5
        (7.042, 2.62, None),
        (-109.853, 2.07, (1.94595, 17.98)),
        (-13.49, 0.8, (1.83481, 42.71)),
        (101.819, d9, None),
        (0.0, 0.3, None),  # 10: stop
        (5.36, 2.31, (1.497, 81.54)),
        (-13.893, 0.1, None),
        (6.596, 1.51, (1.7725, 49.6)),
        (8.76, 0.8, (2.00068, 25.47)),
        (3.811, d15, None),  # 15
        (-863.224, 2.67, (1.7433, 49.33)),
        (-12.066, d17, None),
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
