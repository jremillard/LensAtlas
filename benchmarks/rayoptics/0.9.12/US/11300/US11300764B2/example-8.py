"""US11300764B2/example-8: zoom lens, 14 elements, 16.495 to 77.74 mm, f/3.61 to 5.72. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d20, d23, d25
    1: (16.495, 3.61, 0.8, 19.269, 2.498, 7.924, 14.66),
    2: (36.528, 4.79, 12.57, 5.515, 4.663, 17.849, 15.418),
    3: (77.74, 5.72, 32.398, 1.182, 3.26, 29.971, 17.415),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    6: (0.0, -5.3370017e-05, 1.2857344e-05, 2.749374e-09, -9.9469272e-08, 2.5543665e-09, 2.4298503e-10, -9.4647334e-12),
    7: (0.0, -9.2240206e-05, 2.4601542e-05, -1.0854913e-06, -1.225856e-07, 2.5391244e-08, 3.1239151e-10, -1.1498912e-10),
    11: (0.0, -2.1397479e-04, -4.89379e-06, 3.292103e-06, 9.0515517e-09, -2.1559518e-08, -4.293732e-10, 1.1400081e-11),
    12: (0.0, -2.0580119e-04, -7.8781394e-06, 3.5195188e-06, 5.6459044e-08, -3.4837612e-08, -5.6547589e-10, 1.2284443e-10),
    14: (0.0, -5.8998224e-05, 8.9478792e-07, -1.1123416e-06, 4.079382e-08, 1.0171003e-08, -2.3885984e-09, -1.2813731e-10),
    15: (0.0, -4.3126794e-05, 3.1985514e-06, -2.429859e-06, 3.6302388e-07, -1.980033e-08, -4.7031909e-09, 3.1586098e-10),
    19: (0.0, -1.0850211e-04, 2.2247176e-06, 6.0320674e-06, -2.5907002e-06, 4.3938268e-07, -3.2513951e-08, 7.8340797e-10),
    20: (0.0, 1.1213377e-05, 1.0635823e-05, 3.6812248e-06, -2.0738128e-06, 3.4144147e-07, -2.1331256e-08, 2.8684695e-10),
}  # fmt: skip


def rows(d5, d12, d20, d23, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (116.96901, 1.5, (1.84666, 23.78)),  # 1
        (62.11394, 4.708, (1.65474, 58.76)),
        (393.92446, 0.15, None),
        (50.08602, 4.78, (1.68308, 57.35)),
        (195.33798, d5, None),  # 5
        (416.66645, 1.5, (1.80139, 45.45)),
        (11.69322, 6.093, None),
        (-31.71325, 0.7, (1.78877, 49.12)),
        (57.59597, 4.182, (1.78199, 25.9)),
        (-21.59297, 0.613, None),  # 10
        (-27.18976, 1.2, (1.85135, 40.1)),
        (-55.92124, d12, None),
        (0.0, 0.5, None),  # 13: stop
        (15.27381, 5.029, (1.68948, 31.02)),
        (-58.57788, 0.71, None),  # 15
        (135.18908, 0.6, (1.79459, 25.27)),
        (9.93672, 2.231, (1.5361, 63.61)),
        (16.62362, 1.6, None),
        (14.45534, 4.452, (1.497, 81.61)),
        (-17.34341, d20, None),  # 20
        (1369.27629, 1.999, (1.89286, 20.36)),
        (-36.54413, 0.61, (1.738, 32.33)),
        (17.08005, d23, None),
        (-96.75442, 4.883, (1.51599, 53.22)),
        (-28.74283, d25, None),  # 25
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
