"""US8379114B2/embodiment-6: zoom lens, 13 elements, 4.65 to 70.498 mm, f/3.39 to 6.1. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d23, d25
    1: (4.65, 3.39068, 42.3492, 0.3, 17.6999, 1.4677, 5.5904, 4.297, 0.494366),
    2: (18.5999, 4.71336, None, 11.549, 5.1424, 10.1832, 2.5771, 7.3103, 0.51125),
    3: (70.4984, 6.10116, None, 22.2968, 0.8542, 15.7126, 7.3873, 2.5001, 0.466029),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -1.99668e-04, 8.31248e-06, -1.61821e-07, 9.42854e-10, 0.0),
    8: (0.0, -3.69464e-04, -1.9487e-05, 1.80882e-06, -6.49892e-08, 0.0),
    14: (0.0, -2.42537e-04, -1.73202e-05, 1.99941e-07, -5.74143e-08, 0.0),
    15: (0.0, 3.5331e-04, -2.15028e-05, 6.83562e-07, 0.0, 0.0),
    19: (0.0, 1.76798e-03, 1.01479e-04, -2.20701e-08, 5.30247e-07, 0.0),
    21: (0.0, -3.44609e-06, 3.37595e-06, -1.52317e-08, -1.18245e-09, 0.0),
    22: (0.0, -5.97461e-04, 2.829e-05, -1.54049e-06, 2.96146e-08, -7.59166e-10),
    23: (0.0, -6.67729e-04, 2.20877e-05, -9.57433e-07, -3.56583e-09, 0.0),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.7519, 2.6565, (1.497, 81.6)),  # 1
        (-58.7464, 0.01, (1.56732, 42.8)),
        (-58.7464, 0.75, (2.00272, 19.3)),
        (-134.8674, 0.15, None),
        (27.1946, 1.573, (1.6968, 55.5)),  # 5
        (83.0216, d6, None),
        (28.896, 0.3, (1.85135, 40.1)),
        (5.1571, 3.7895, None),
        (-7.9388, 0.3, (1.713, 53.9)),
        (-256.7258, 0.15, None),  # 10
        (27.6294, 1.2145, (1.94595, 18)),
        (-33.2046, d12, None),
        (0.0, 0.3, None),  # 13: stop
        (4.908, 3.0747, (1.52501, 70.3)),
        (-13.2456, 0.7879, None),  # 15
        (-17.7887, 1.0934, (1.6968, 55.5)),
        (-6.5943, 0.01, (1.56732, 42.8)),
        (-6.5943, 0.4, (1.684, 31.3)),
        (22.6077, d19, None),
        (63.006, 0.5, (1.684, 31.3)),  # 20
        (15.88, d21, None),
        (11.6645, 1.9196, (1.52501, 70.3)),
        (-68.0018, d23, None),
        (0.0, 0.78, (1.5168, 64.2)),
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
