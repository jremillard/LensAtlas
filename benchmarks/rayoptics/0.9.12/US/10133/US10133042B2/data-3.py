"""US10133042B2/data-3: zoom lens, 15 elements, 4.3 to 107.51 mm, f/1.6 to 2.8. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d15, d20, d23
    1: (4.3, 1.6, 32.42, 0.6, 34.6, 7.81, 1.06),
    2: (41.27, 2.3, 4.16, 28.07, 7.12, 2.96, 5.9),
    3: (107.51, 2.8, 1.6, 34.11, 1.09, 5.9, 2.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (-0.560023, -1.74736e-05, 7.47031e-08, 4.61435e-10, 3.61807e-12),
    18: (-10.2773, 4.96465e-05, -1.58566e-08, 0.0, 0.0),
    21: (-2.12509, 9.388e-05, -4.2159e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d20, d23):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (75.072, 1.25, (1.84666, 23.9)),  # 1
        (42.077, 5.16, (1.59522, 67.7)),
        (275.653, 0.1, None),
        (48.62, 3.83, (1.59522, 67.7)),
        (290.06, 0.1, None),  # 5
        (38.246, 2.8, (1.59522, 67.7)),
        (73.11, d7, None),
        (645.649, 0.45, (2.001, 29.1)),
        (7.918, 2.5, None),
        (-24.21, 1.09, (1.92286, 18.9)),  # 10
        (-11.638, 0.4, (2.001, 29.1)),
        (36.437, 0.2, None),
        (17.325, 2.38, (1.92286, 18.9)),
        (-13.083, 0.4, (2.001, 29.1)),
        (-3317.995, d15, None),  # 15
        (0.0, 1.0, None),  # 16: stop
        (11.297, 5.24, (1.76802, 49.2)),
        (-62.548, 0.8, None),
        (19.527, 0.55, (2.001, 29.1)),
        (9.075, d20, None),  # 20
        (11.849, 3.34, (1.76802, 49.2)),
        (-15.947, 0.5, (2.10205, 16.8)),
        (-29.341, d23, None),
        (39.717, 0.5, (1.883, 40.8)),
        (8.483, 1.35, None),  # 25
        (0.0, 9.5, (1.95375, 32.3)),
        (0.0, 0.3, None),
        (11.703, 1.88, (1.51742, 52.4)),
        (-57.267, 4.3, None),
        (0.0, 1.44, (1.51633, 64.1)),  # 30
        (0.0, 0.5, None),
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
