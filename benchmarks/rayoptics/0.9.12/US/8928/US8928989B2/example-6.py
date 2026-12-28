"""US8928989B2/example-6: zoom lens, 13 elements, 5.15 to 72.05 mm, f/3.31 to 6.07. RayOptics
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
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d23, d25, d27, d31
    1: (5.15, 3.31, 33.51, 0.68, 7.04, 13.16, 1.26, 7.34, 7.92, 0.49493),
    2: (16.68, 4.55, 13.08, 7.7, 2.34, 4.6, 9.82, 7.2, 8.06, 0.477074),
    3: (72.05, 6.07, 3.08, 16.59, 0.83, 0.3, 14.12, 12.37, 2.89, 0.442388),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.384786, 6.27857e-05, 4.96701e-07, 9.99933e-08, -9.53117e-10),
    16: (-0.690777, -2.90468e-05, -2.03489e-07, -3.95408e-09, 0.0),
    17: (-33.242, -5.36955e-05, 0.0, 0.0, 0.0),
    26: (0.0, -2.18835e-05, -5.64572e-08, -1.39247e-09, 0.0),
}  # fmt: skip


def rows(d5, d11, d15, d23, d25, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.995, 1.1, (1.84666, 23.8)),  # 1
        (19.237, 4.0, (1.59282, 68.6)),
        (129.013, 0.1, None),
        (21.484, 2.0, (1.7725, 49.6)),
        (77.246, d5, None),  # 5
        (2770.857, 1.05, (1.85135, 40.1)),
        (6.075, 3.88, None),
        (-14.789, 0.6, (1.883, 40.8)),
        (35.129, 0.1, None),
        (19.661, 2.5, (1.94595, 18)),  # 10
        (-27.291, d11, None),
        (0.0, 8.0, (1.834, 37.2)),
        (0.0, 0.81, None),
        (-16.935, 0.6, (1.883, 40.8)),
        (-34.443, d15, None),  # 15
        (8.939, 2.6, (1.55332, 71.7)),
        (-37.742, 1.0, None),
        (0.0, 1.0, None),  # 18: stop
        (11.439, 0.6, (1.8061, 33.3)),
        (7.214, 1.18, None),  # 20
        (13.305, 2.8, (1.497, 81.5)),
        (-7.865, 0.6, (1.883, 40.8)),
        (-15.269, d23, None),
        (-37.463, 0.7, (1.48749, 70.2)),
        (13.868, d25, None),  # 25
        (13.687, 3.15, (1.48749, 70.2)),
        (-25.41, d27, None),
        (0.0, 0.3, (1.51633, 64.1)),
        (0.0, 1.5, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 30
        (0.0, d31, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
