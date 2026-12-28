"""US9851582B2/example-5: zoom lens, 16 elements, 3.94 to 117.14 mm, f/1.85 to 3.3. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d16, d27, d30
    1: (3.94, 1.85, 36.9, 0.71, 39.18, 8.86, 4.33, 9.03),
    2: (25.79, 2.67, 6.09, 28.85, 11.04, 5.15, 1.82, 15.26),
    3: (117.14, 3.3, 1.34, 38.22, 1.66, 3.09, 12.23, 6.91),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (-1.04299, 4.53942e-05, 1.60642e-07, 2.20262e-11),
    18: (-61.9472, 4.00026e-05, -5.05699e-08, 0.0),
}  # fmt: skip


def rows(d7, d15, d16, d27, d30):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (154.38, 1.76, (1.8061, 33.3)),  # 1
        (48.911, 6.68, (1.437, 95.1)),
        (-191.883, 0.17, None),
        (65.434, 3.13, (1.497, 81.5)),
        (393.082, 0.17, None),  # 5
        (35.355, 4.36, (1.59522, 67.7)),
        (136.223, d7, None),
        (118.188, 0.79, (1.883, 40.8)),
        (8.067, 3.39, None),
        (466.002, 0.6, (2.00069, 25.5)),  # 10
        (53.941, 1.32, None),
        (-22.7, 0.75, (1.91082, 35.3)),
        (54.499, 0.19, None),
        (24.698, 2.16, (2.10205, 16.8)),
        (-98.944, d15, None),  # 15
        (0.0, d16, None),  # 16: stop
        (11.851, 3.54, (1.75501, 51.2)),
        (-75.163, 1.61, None),
        (408.966, 0.75, (1.7495, 35.3)),
        (10.31, 0.39, None),  # 20
        (13.233, 3.63, (1.43387, 95.1)),
        (-13.688, 0.17, None),
        (-19.138, 0.6, (1.61272, 58.7)),
        (16.034, 2.06, None),
        (33.988, 2.5, (1.497, 81.5)),  # 25
        (-11.947, 0.6, (1.6968, 55.5)),
        (-23.512, d27, None),
        (16.243, 2.97, (1.59522, 67.7)),
        (-16.217, 0.6, (1.90366, 31.3)),
        (-36.089, d30, None),  # 30
        (0.0, 2.01, (1.51633, 64.1)),
        (0.0, 1.0, None),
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
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
