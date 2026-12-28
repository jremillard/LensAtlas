"""US7880975B2/embodiment-1: zoom lens, 11 elements, 4.92 to 127.52 mm, f/2.54 to 5.64. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d17, d20
    1: (4.92, 2.54, 37.89, 0.85, 22.29, 10.82, 6.26, 5.82),
    2: (12.34, 3.52, 17.25, 11.48, 15.8, 2.91, 10.04, 8.89),
    3: (127.52, 5.64, 1.72, 28.25, 0.65, 1.16, 26.39, 0.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.206781, -1.88626e-06, -3.06976e-09, 4.86779e-13, -8.96638e-15),
    6: (169.656, -8.87159e-05, 7.53209e-06, -1.17061e-07, 6.795e-10),
    7: (0.843206, -3.10567e-04, 3.13866e-06, 2.25259e-07, -6.66218e-09),
    13: (-1.09108, 2.16722e-04, 2.10787e-06, -3.495e-08, -1.79005e-09),
    15: (-176.434, 2.98374e-04, -1.23138e-05, 5.76075e-07, -1.05209e-09),
    18: (3.36325, -1.60088e-05, -9.53894e-07, 3.38021e-08, -3.27966e-10),
}  # fmt: skip


def rows(d5, d11, d12, d17, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (57.354, 1.7, (1.84666, 23.9)),  # 1
        (36.789, 5.79, (1.43875, 95)),
        (-365.826, 0.1, None),
        (29.485, 4.81, (1.618, 63.3)),
        (231.881, d5, None),  # 5
        (-111.48, 1.0, (2.0033, 28.3)),
        (9.244, 3.64, None),
        (-17.15, 0.9, (1.62041, 60.3)),
        (13.623, 0.0, None),
        (13.623, 1.92, (1.92286, 18.9)),  # 10
        (-132.561, d11, None),
        (0.0, d12, None),  # 12: stop
        (7.374, 3.49, (1.801, 35)),
        (405.249, 0.7, None),
        (40.401, 0.6, (2.0033, 28.3)),  # 15
        (4.573, 2.83, (1.497, 81.5)),
        (0.0, d17, None),
        (23.251, 1.87, (1.83481, 42.7)),
        (-16.973, 0.5, (1.84666, 23.9)),
        (-65.64, d20, None),  # 20
        (0.0, 0.75, (1.51633, 64.1)),
        (0.0, 3.55, None),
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
