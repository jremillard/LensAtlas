"""US11635601B2/example-8: zoom lens, 17 elements, 46.36 to 97.11 mm, f/4.1 to 4.11. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d3, d13, d28
    1: (46.36, 4.1, 1.29, 15.21, 4.0),
    2: (64.4, 4.1, 8.13, 9.61, 16.24),
    3: (97.11, 4.11, 21.88, 4.25, 28.06),
}

ASPHERES = {  # surface: K, A4, A5, ... A20
    6: (0.0, 1.0804616e-05, -1.0861695e-07, -4.9211873e-10, 1.5486671e-09, -1.1895788e-11, -3.3605486e-12, -1.4635778e-13, 1.9777406e-15, -7.0644995e-16, 2.411431e-18, 1.6780244e-18, 1.447075e-19, 1.6708042e-20, -1.2033172e-21, 3.8594207e-24, -2.1146143e-24, 6.0161154e-26),
    7: (0.0, 4.262898e-06, -2.5008592e-07, 1.9947795e-08, -3.2063472e-10, -3.5307127e-11, 7.7545494e-13, -1.2130766e-14, -7.8407052e-15, -2.0618279e-15, -3.9581929e-17, 5.8808786e-18, 6.7568975e-19, 2.4143162e-20, -2.4774184e-21, -6.1439722e-23, -6.7388324e-24, 4.4629509e-25),
    15: (0.0, -4.9503415e-06, -1.3282099e-07, 1.4894618e-08, -7.3884888e-11, -1.3426671e-11, -5.5312779e-13, 1.189714e-14, 4.4394197e-15, 3.9230121e-16, 2.1287093e-17, 1.445639e-19, -1.5487043e-19, -2.5574357e-20, -7.8511411e-22, 2.2414516e-22, 7.269061e-24, -7.2110226e-25),
    16: (0.0, 5.7278612e-06, -1.2932117e-07, 1.4986295e-08, -7.7523513e-11, 5.1063614e-12, 5.3033169e-13, -5.8787093e-15, -3.1009376e-15, -2.3044408e-16, 2.2426958e-18, 1.5634878e-18, 1.3145036e-19, 1.8951062e-20, 1.3752989e-22, -1.7593632e-22, -1.5235957e-24, 4.3001125e-25),
    20: (0.0, 1.1996954e-06, 2.0697851e-07, -9.9794838e-09, -5.3310338e-10, 2.8222218e-11, 4.3327061e-12, 2.0581582e-13, -5.2559117e-15, -2.0462683e-15, -1.963501e-16, 7.8327944e-19, 2.4121751e-18, -9.3420875e-20, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d13, d28):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (51.958, 1.75, (1.90366, 31.31)),  # 1
        (35.3295, 11.12, (1.6968, 55.53)),
        (199.2411, d3, None),
        (127.5812, 1.4, (1.881, 40.14)),
        (22.5277, 6.5, None),  # 5
        (91.6674, 3.96, (1.51633, 64.06)),
        (6780.1374, 2.32, None),
        (-53.7583, 1.33, (1.48749, 70.24)),
        (35.4438, 6.01, (1.95375, 32.32)),
        (-193.8685, 10.4, None),  # 10
        (-38.452, 1.01, (1.72916, 54.68)),
        (144.063, 2.01, (1.92286, 18.9)),
        (1715.6865, d13, None),
        (0.0, 2.0, None),  # 14: stop
        (34.9052, 6.41, (1.6935, 53.2)),  # 15
        (-109.6137, 1.93, None),
        (112.226, 4.94, (2.00069, 25.46)),
        (30.2319, 8.7, (1.43875, 94.66)),
        (-42.6574, 1.5, None),
        (-136.3914, 1.08, (1.59735, 22.3)),  # 20
        (-89.7987, 1.0, (1.497, 81.54)),
        (46.4858, 4.69, None),
        (39.7338, 7.72, (1.497, 81.54)),
        (-34.5543, 6.75, None),
        (-55.1801, 1.11, (2.00272, 19.32)),  # 25
        (-64.9389, 9.84, None),
        (-21.4496, 1.2, (1.6968, 55.53)),
        (-56.416, d28, None),
        (-108.753, 4.5, (1.84666, 23.78)),
        (-61.7915, 27.88, None),  # 30
        (0.0, 3.2, (1.5168, 64.2)),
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
