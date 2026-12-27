"""US8437090B2/example-4: zoom lens, 11 elements, 6.29 to 80 mm, f/3.48 to 6.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d22
    1: (6.29, 3.48, 32.02, 1.14, 15.48, 1.0, 3.69, 8.32),
    2: (25.29, 4.85, None, 13.69, 3.43, 2.11, 1.5, 16.49),
    3: (80.0, 6.09, None, 23.74, 0.5, 1.82, 21.63, 5.21),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.6926, 7.35961e-04, 4.02138e-06, 4.27135e-07, -1.8216e-08),
    12: (-1.35343, 5.7048e-05, 3.68881e-06, 3.75286e-06, -2.39096e-07),
    13: (-155.159, -4.68124e-05, 1.55281e-05, 2.92922e-06, -2.03532e-07),
}  # fmt: skip


def rows(d5, d11, d18, d20, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.137, 0.8, (1.84666, 23.9)),  # 1
        (26.751, 2.0, (1.497, 81.5)),
        (316.073, 0.2, None),
        (25.509, 1.8, (1.6968, 55.5)),
        (138.29, d5, None),  # 5
        (-45.848, 0.9, (1.85135, 40.1)),
        (6.967, 1.51, None),
        (-26.682, 0.6, (1.804, 46.6)),
        (19.054, 0.2, None),
        (10.997, 1.2, (1.94595, 18)),  # 10
        (64.566, d11, None),
        (7.931, 1.4, (1.58313, 59.4)),
        (-49.743, 0.92, None),
        (0.0, 1.48, None),  # 14: stop
        (15.005, 0.6, (1.94595, 18)),  # 15
        (7.889, 0.42, None),
        (28.965, 1.45, (1.60311, 60.6)),
        (-11.148, d18, None),
        (-18.255, 0.5, (1.48749, 70.2)),
        (31.033, d20, None),  # 20
        (14.715, 1.8, (1.6968, 55.5)),
        (95.464, d22, None),
        (0.0, 0.8, (1.51633, 64.1)),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
