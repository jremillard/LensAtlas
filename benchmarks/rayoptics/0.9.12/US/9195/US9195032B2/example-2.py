"""US9195032B2/example-2: zoom lens, 8 elements, 4.51 to 17.29 mm, f/2.05 to 4.81. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (4.51, 2.05, 41.925, 18.1, 3.2, 2.46, 1.71),
    2: (8.74, 3.26, None, 10.33, 1.19, 13.22, 0.73),
    3: (17.29, 4.81, None, 1.1, 2.84, 21.03, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.02651e-04, 2.83302e-06, -4.57126e-08, 2.94908e-10),
    2: (-0.394, -3.64706e-04, 5.3967e-07, -4.12932e-08, 0.0),
    8: (-0.279, -8.84624e-05, 3.94663e-07, 0.0, 0.0),
    9: (0.0, 2.79476e-04, -1.38828e-06, 1.48287e-08, 0.0),
    16: (0.0, -1.22727e-04, 8.94531e-06, -5.91601e-07, 0.0),
    17: (0.0, -3.46583e-04, -2.54819e-06, 4.74526e-07, 0.0),
    18: (0.0, 1e-03, -3.17235e-05, 9.68103e-07, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-54.294, 0.7, (1.7432, 49.34)),  # 1
        (6.845, 2.61, None),
        (0.0, 9.8, (1.83481, 42.71)),
        (0.0, 0.2, None),
        (22.599, 1.43, (1.92286, 18.9)),  # 5
        (45.973, d6, None),
        (0.0, 0.5, None),  # 7: stop
        (8.871, 2.98, (1.58313, 59.38)),
        (-23.063, 0.2, None),
        (8.797, 2.16, (1.51633, 64.14)),  # 10
        (17.916, 0.5, (1.84666, 23.78)),
        (6.177, 1.19, None),
        (-787.254, 1.37, (1.497, 81.54)),
        (-11.469, d14, None),
        (24.0, 0.7, (1.51633, 64.14)),  # 15
        (7.134, d16, None),
        (28.124, 2.82, (1.58313, 59.38)),
        (-9.074, d18, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),  # 20
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
