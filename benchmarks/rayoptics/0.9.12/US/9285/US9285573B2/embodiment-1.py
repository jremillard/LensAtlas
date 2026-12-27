"""US9285573B2/embodiment-1: zoom lens, 13 elements, 4.645 to 43.623 mm, f/3.19 to 5.8. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d21, d23, d25
    1: (4.6449, 3.19247, 42.5914, 0.3063, 16.7125, 3.1, 2.9127, 0.778167),
    2: (14.2408, 4.33397, None, 7.9591, 5.2676, 4.6876, 6.6947, 0.762871),
    3: (43.6229, 5.80463, None, 15.881, 0.3, 13.9219, 3.1688, 0.761685),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, -3.89079e-04, 4.98917e-05, -1.89028e-06, 3.10699e-08, -1.99009e-10, 0.0),
    8: (0.0, -7.18555e-04, 3.47356e-05, 2.99389e-06, -3.29477e-07, 1.83371e-08, -4.67338e-10),
    9: (0.0, -3.01424e-05, 1.09721e-05, -1.8034e-06, 1.7403e-07, -6.08132e-09, 6.70912e-11),
    14: (0.0, -1.01933e-04, 9.17188e-05, -2.38544e-05, 5.70399e-06, -4.54685e-07, 9.77076e-09),
    15: (0.0, 1.03317e-03, 7.86252e-05, -2.01278e-06, 8.02553e-07, 2.13081e-07, -2.40496e-08),
    22: (0.0, -6.34089e-05, -1.95567e-06, -1.07258e-06, 6.45858e-09, 0.0, 0.0),
    23: (0.0, 1.99061e-05, -1.83589e-05, -4.73078e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.1664, 0.65, (1.84666, 23.8)),  # 1
        (16.8726, 0.01, (1.56732, 42.8)),
        (16.8726, 2.2937, (1.497, 81.6)),
        (58.0822, 0.15, None),
        (22.5601, 1.6884, (1.8042, 46.5)),  # 5
        (113.6017, d6, None),
        (479.6458, 0.3, (1.8047, 41)),
        (5.3533, 3.5551, None),
        (-13.0653, 0.4, (1.772, 50)),
        (1020.1253, 0.15, None),  # 10
        (19.5586, 1.0781, (1.94595, 18)),
        (-89.6361, d12, None),
        (0.0, 0.0, None),  # 13: stop
        (5.1774, 2.2351, (1.51845, 70)),
        (-22.9079, 0.7332, None),  # 15
        (7.1279, 2.0974, (1.744, 44.7)),
        (-6.8358, 0.01, (1.56732, 42.8)),
        (-6.8358, 0.3, (1.90366, 31.3)),
        (4.357, 1.2885, None),
        (13.8128, 0.896, (1.497, 81.6)),  # 20
        (859.8763, d21, None),
        (17.5162, 1.345, (1.772, 50)),
        (96.7809, d23, None),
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
