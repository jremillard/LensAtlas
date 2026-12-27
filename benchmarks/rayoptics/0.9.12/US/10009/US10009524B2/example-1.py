"""US10009524B2/example-1: zoom lens, 14 elements, 11.261 to 32.531 mm, f/1.77 to 2.91. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d2, d4, d10, d15, d21, d23, d25
    1: (11.2612, 1.76551, 41.3938, 0.7165, 13.7558, 1.6811, 11.4515, 5.0978, 12.6772, 0.821627),
    2: (19.1449, 2.5139, None, 7.7275, 6.979, 2.99, 6.1943, 13.6054, 13.6458, 0.829343),
    3: (32.5307, 2.9114, None, 16.6911, 4.0594, 3.6811, 1.37, 24.7534, 13.5187, 0.797066),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 4.0433e-05, -5.92449e-08, -1.80291e-09, 1.41335e-11, -3.271e-14),
    4: (0.0, 5.69066e-07, 8.11958e-07, -1.24411e-08, 5.48832e-11, 0.0),
    10: (0.0, 8.18947e-05, 4.95376e-07, -3.42721e-09, 1.05655e-10, 0.0),
    11: (0.0, 7.43261e-05, 3.73289e-07, -5.11294e-09, 1.31843e-10, 0.0),
    16: (0.0, -3.76482e-05, 1.07311e-07, -1.38939e-09, 1.81605e-11, 0.0),
    17: (0.0, 2.30876e-05, 9.80261e-09, -7.67882e-10, 1.93662e-11, 0.0),
    22: (0.0, -4.64106e-06, 1.86129e-07, -1.86394e-09, 6.69528e-12, 0.0),
    23: (0.0, 1.67447e-05, 2.00177e-07, -2.19294e-09, 7.81576e-12, 0.0),
}  # fmt: skip


def rows(d2, d4, d10, d15, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (40.7214, 4.2249, (1.59282, 68.6)),  # 1
        (-1385.6544, d2, None),
        (-112.9266, 1.1, (1.805, 41)),
        (13.1195, d4, None),
        (-42.5513, 0.5, (1.80518, 25.5)),  # 5
        (27.4462, 0.01, (1.56732, 42.8)),
        (27.4462, 2.0764, (1.91082, 35.3)),
        (-27.4462, 1.301, None),
        (-25.4603, 0.5, (1.68826, 31.1)),
        (-69.4222, d10, None),  # 10
        (-19.5955, 0.5, (1.58332, 59.3)),
        (121.9154, 0.01, (1.56732, 42.8)),
        (121.9154, 1.9221, (2.00272, 19.3)),
        (-29.9134, 0.51, None),
        (0.0, d15, None),  # 15: stop
        (18.8036, 6.0, (1.55343, 71.5)),
        (-24.3593, 0.15, None),
        (24.7292, 3.5866, (1.7725, 49.6)),
        (-41.5809, 0.01, (1.56732, 42.8)),
        (-41.5809, 0.9796, (1.84666, 23.8)),  # 20
        (13.9152, d21, None),
        (19.639, 4.6295, (1.55343, 71.5)),
        (9746.5098, d23, None),
        (0.0, 1.1, (1.5168, 64.2)),
        (0.0, d25, None),  # 25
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
