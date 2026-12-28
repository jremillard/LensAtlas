"""US9804369B2/embodiment-5: zoom lens, 14 elements, 4.85 to 116.09 mm, f/1.65 to 4. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d7, d14, d20, d25
    1: (4.85, 1.65, 33.81, 0.6, 27.19, 10.82, 7.73),
    2: (39.12, 3.49, 4.75, 21.55, 6.24, 3.77, 14.78),
    3: (116.09, 4.0, 1.6, 26.79, 1.0, 16.55, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (91.3879, -1.22707e-03, 3.20881e-05, -3.80905e-07, -1.69004e-08),
    11: (-23.2309, -1.4206e-03, 3.44555e-05, -7.89692e-07, -5.23523e-09),
    16: (-0.43869, -4.08007e-05, 7.92561e-08, 4.38561e-09, -7.57322e-11),
    17: (12.3404, 9.72088e-05, 1.63501e-07, -2.03402e-09, -1.33408e-11),
}  # fmt: skip


def rows(d7, d14, d20, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (56.799, 1.25, (1.84666, 23.8)),  # 1
        (34.251, 5.31, (1.497, 81.5)),
        (279.634, 0.15, None),
        (36.185, 3.55, (1.497, 81.5)),
        (139.79, 0.1, None),  # 5
        (29.719, 2.8, (1.6968, 55.5)),
        (64.004, d7, None),
        (45.698, 0.6, (2.001, 29.1)),
        (5.822, 3.65, None),
        (-48.405, 0.6, (1.76802, 49.2)),  # 10
        (35.061, 0.12, None),
        (43.892, 0.5, (1.91082, 35.3)),
        (11.45, 2.17, (1.95906, 17.5)),
        (-132.546, d14, None),
        (0.0, 1.0, None),  # 15: stop
        (10.559, 4.17, (1.6935, 53.2)),
        (-40.951, 0.18, None),
        (18.894, 0.91, (1.60311, 60.6)),
        (25.147, 0.6, (2.001, 29.1)),
        (9.225, d20, None),  # 20
        (19.776, 3.57, (1.60311, 60.6)),
        (-10.881, 0.6, (2.00069, 25.5)),
        (-22.189, 0.15, None),
        (-118.535, 1.28, (1.51633, 64.1)),
        (-24.533, d25, None),  # 25
        (0.0, 1.5, (1.515, 70)),
        (0.0, 3.8, None),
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
