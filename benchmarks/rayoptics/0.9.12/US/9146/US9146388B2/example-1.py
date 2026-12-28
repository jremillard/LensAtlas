"""US9146388B2/example-1: zoom lens, 14 elements, 4.8 to 145.9 mm, f/1.8 to 4.8. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d13, d20, d23
    1: (4.8, 1.8, 32.0, 0.6, 38.34, 1.0, 7.02),
    2: (54.39, 3.6, 3.16, 30.81, 8.13, 5.8, 2.22),
    3: (145.9, 4.8, 1.18, 36.14, 2.8, 0.8, 7.22),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-0.198282, -2.37056e-05, 6.56385e-08, 5.49759e-10),
    16: (0.0, 1.55533e-04, -3.59762e-07, 0.0),
    20: (-7.8222, -6.67733e-05, 1.59117e-06, 0.0),
}  # fmt: skip


def rows(d7, d13, d20, d23):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (61.944, 1.3, (1.85124, 24.5)),  # 1
        (39.165, 3.59, (1.497, 81.5)),
        (270.91, 0.15, None),
        (59.615, 2.46, (1.497, 81.5)),
        (289.229, 0.15, None),  # 5
        (34.97, 2.93, (1.59522, 67.7)),
        (98.692, d7, None),
        (40.531, 0.55, (1.883, 40.8)),
        (6.195, 3.64, None),
        (-21.145, 0.5, (1.7725, 49.6)),  # 10
        (21.763, 0.2, None),
        (12.645, 1.47, (1.95906, 17.5)),
        (38.528, d13, None),
        (0.0, 1.0, None),  # 14: stop
        (10.358, 4.97, (1.6935, 53.2)),  # 15
        (-111.278, 0.15, None),
        (12.612, 0.6, (1.95906, 17.5)),
        (7.987, 1.44, None),
        (10.985, 3.8, (1.4971, 81.6)),
        (-20.029, d20, None),  # 20
        (49.485, 0.55, (1.883, 40.8)),
        (5.55, 1.04, (1.95906, 17.5)),
        (7.212, d23, None),
        (0.0, 9.0, (1.90366, 31.3)),
        (0.0, 1.5, None),  # 25
        (11.37, 0.5, (1.95906, 17.5)),
        (7.714, 3.1, (1.62299, 58.2)),
        (-16.811, 2.5, None),
        (0.0, 1.44, (1.51633, 64.1)),
        (0.0, 0.5, None),  # 30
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
