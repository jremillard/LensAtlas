"""US11314065B2/example-2: zoom lens, 14 elements, 6.18 to 182.67 mm, f/2.06 to 4.64. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d15, d19, d21, d27
    1: (6.18, 2.06, 36.1, 1.14, 49.71, 17.35, 7.42, 3.07, 14.15),
    2: (40.49, 3.86, None, 34.89, 15.97, 1.49, 4.35, 12.52, 23.63),
    3: (182.67, 4.64, None, 49.35, 1.5, 1.5, 1.98, 32.42, 6.1),
}

ASPHERES = {  # surface: K, A4
    16: (-0.516072, -9.09293e-06),
    17: (0.0, 1.27349e-05),
}  # fmt: skip


def rows(d7, d14, d15, d19, d21, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (111.275, 1.53, (1.8919, 37.1)),  # 1
        (49.992, 5.53, (1.497, 81.5)),
        (-14027.8, 0.17, None),
        (53.558, 3.62, (1.497, 81.5)),
        (211.028, 0.17, None),  # 5
        (59.823, 3.51, (1.497, 81.5)),
        (407.517, d7, None),
        (-456.451, 0.83, (1.83481, 42.7)),
        (12.92, 6.06, None),
        (-26.535, 2.11, (1.963, 24.1)),  # 10
        (-16.317, 0.71, (1.804, 46.5)),
        (81.362, 0.17, None),
        (31.966, 2.26, (1.963, 24.1)),
        (418.296, d14, None),
        (0.0, d15, None),  # 15: stop
        (11.038, 4.59, (1.55332, 71.7)),
        (-112.788, 2.55, None),
        (27.415, 1.17, (1.8919, 37.1)),
        (9.856, d19, None),
        (25.742, 1.33, (1.48749, 70.2)),  # 20
        (349.321, d21, None),
        (21.615, 1.96, (1.6968, 55.5)),
        (-129.475, 0.61, None),
        (-27.326, 0.6, (1.60342, 38)),
        (18.051, 1.49, None),  # 25
        (20.275, 3.38, (1.48749, 70.2)),
        (-21.505, d27, None),
        (0.0, 0.92, (1.51633, 64.1)),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
