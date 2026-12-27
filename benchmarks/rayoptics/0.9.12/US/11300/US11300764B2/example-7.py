"""US11300764B2/example-7: zoom lens, 14 elements, 16.5 to 68.042 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d20, d23, d25
    1: (16.5, 4.12, 0.8, 17.213, 2.497, 6.364, 16.346),
    2: (34.12, 4.12, 15.662, 6.756, 4.102, 15.608, 15.9),
    3: (68.042, 4.12, 30.734, 1.182, 2.872, 26.54, 20.967),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    6: (0.0, 1.8091328e-05, 5.1803351e-06, -1.980378e-07, -3.7487095e-08, 1.2484754e-09, 9.2233607e-11, -3.3072791e-12),
    7: (0.0, -1.2314959e-05, 1.5867207e-05, -1.0912822e-06, -2.6542143e-08, 1.7170655e-08, -8.6841684e-11, -6.4486092e-11),
    11: (0.0, -2.5016662e-04, -5.0108301e-06, 3.7868352e-06, -2.8809156e-08, -2.7839049e-08, -6.3320407e-11, 5.4737239e-11),
    12: (0.0, -2.4329153e-04, -4.8645063e-06, 3.6275866e-06, -2.4969052e-08, -3.0653783e-08, 4.3472503e-11, 9.5255312e-11),
    14: (0.0, -8.0910133e-05, 1.0582953e-05, -2.2364914e-06, -6.6409847e-08, 3.4546021e-08, -1.2577609e-09, -2.3812027e-10),
    15: (0.0, -5.5923151e-05, 1.0415673e-05, -3.501971e-06, 3.2795082e-07, 4.0349678e-09, -4.4216452e-09, 2.014748e-10),
    19: (0.0, -6.0529074e-05, -1.284289e-05, 8.0452982e-06, -2.4875696e-06, 4.013409e-07, -3.2658987e-08, 9.8120085e-10),
    20: (0.0, 2.8994012e-05, -2.9594968e-06, 5.2756847e-06, -1.9390444e-06, 3.0612004e-07, -2.1920891e-08, 4.9326041e-10),
}  # fmt: skip


def rows(d5, d12, d20, d23, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (113.64101, 1.5, (1.84666, 23.78)),  # 1
        (58.14689, 4.447, (1.71345, 55.83)),
        (211.06714, 0.15, None),
        (51.16998, 4.623, (1.75865, 52.14)),
        (183.59726, d5, None),  # 5
        (416.72917, 1.5, (1.80139, 45.45)),
        (12.09655, 5.782, None),
        (-29.29465, 0.71, (1.84701, 43.3)),
        (416.72918, 3.417, (1.87068, 21.47)),
        (-22.00226, 0.936, None),  # 10
        (-24.1767, 1.2, (1.83135, 33.6)),
        (-47.50496, d12, None),
        (0.0, 0.5, None),  # 13: stop
        (17.67089, 5.666, (1.68948, 31.02)),
        (-46.67564, 0.15, None),  # 15
        (77.29506, 0.6, (1.847, 22.65)),
        (12.52123, 2.313, (1.54544, 63.25)),
        (17.13631, 1.6, None),
        (16.87557, 5.634, (1.497, 81.61)),
        (-17.56029, d20, None),  # 20
        (233.79674, 1.952, (1.89286, 20.36)),
        (-55.17846, 0.61, (1.738, 32.33)),
        (18.4802, d23, None),
        (-92.29233, 4.722, (1.68005, 57.5)),
        (-31.8384, d25, None),  # 25
        (0.0, 2.85, (1.5168, 64.2)),
        (0.0, 1.0, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
