"""US7307797B2/embodiment-7: zoom lens, 12 elements, 4.92 to 47.23 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d14, d20, d22, d27; F/4 is assumed, no result depends on it
    1: (4.92, 4.0, 1.5464, 16.3815, 4.6854, 7.7435, 0.938289),
    2: (15.29, 4.0, 9.1215, 5.8973, 7.5676, 15.3457, 0.90387),
    3: (47.23, 4.0, 17.0304, 1.29, 17.2043, 10.3157, 0.945909),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-1.6874, 3.3858e-04, 2.177e-06, 2.36e-07, -6.3699e-09),
    18: (0.0, -4.0324e-04, -3.0211e-06, -7.9683e-07, 2.6957e-08),
    21: (-0.66488, -8.4504e-06, 6.5101e-07, 6.6053e-09, -1.0698e-09),
}  # fmt: skip


def rows(d5, d14, d20, d22, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.978, 0.86, (1.84666, 23.78)),  # 1
        (21.193, 4.042, (1.48749, 70.45)),
        (0.0, 0.129, None),
        (21.418, 2.666, (1.7725, 49.65)),
        (83.587, d5, None),  # 5
        (83.587, 0.559, (1.83481, 42.72)),
        (5.332, 3.013, None),
        (0.0, 3.87, (1.62299, 58.17)),
        (0.0, 3.87, (1.62299, 58.17)),
        (0.0, 0.3716, None),  # 10
        (-13.762, 0.6192, (1.60602, 57.44)),
        (16.681, 0.2641, None),
        (39.29, 1.72, (1.84666, 23.78)),
        (-20.706, d14, None),  # 14: stop
        (0.0, 1.548, None),  # 15
        (8.322, 1.72, (1.8061, 40.73)),
        (117.23, 2.121, None),
        (9.757, 1.72, (1.66547, 55.18)),
        (-11.523, 0.516, (1.80518, 25.46)),
        (6.08, d20, None),  # 20
        (9.946, 1.462, (1.51443, 63.28)),
        (26.945, d22, None),
        (12.405, 1.978, (1.6968, 55.48)),
        (-12.405, 0.516, (1.7552, 27.52)),
        (-23.164, 0.43, None),  # 25
        (0.0, 0.774, (1.5168, 64.2)),
        (0.0, d27, None),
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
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
