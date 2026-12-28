"""US9250427B2/example-2: zoom lens, 16 elements, 10 to 12.6 mm, f/1.73 to 1.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, object distance, d6, d8, d10, d14, d17, d27, d31
    1: (10.0, 1.73, 1e10, 8.3717, 6.8213, 15.4062, 10.8283, 8.381, 0.5071, 0.001021),
    2: (12.87, 1.91, 1e10, 8.3717, 6.8213, 4.9622, 17.3326, 1.5298, 11.298, 0.001904),
    3: (9.91, 1.73, 1300.0, 7.4617, 4.6938, 18.5837, 10.8283, 8.381, 0.5071, 0.001015),
    4: (12.76, 1.91, 1300.0, 7.4617, 4.6938, 8.1397, 17.3326, 1.5298, 11.298, 0.001895),
    5: (9.79, 1.73, 480.0, 6.0844, 1.3844, 23.4931, 10.8283, 8.381, 0.5071, 0.00101),
    6: (12.6, 1.91, 480.0, 6.0844, 1.3844, 13.0491, 17.3326, 1.5298, 11.298, 0.001886),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 7.3014053e-06, -5.8023678e-09, 4.4850996e-12, -2.407383e-15, 8.0989916e-19, -1.1439015e-22),
    2: (0.0, 3.5956698e-06, -3.9014465e-09, -2.9119367e-12, 4.8716622e-15, -2.3572798e-18, 4.027868e-22),
    9: (-0.10976782, -2.5784823e-05, 3.0034013e-08, -2.6876778e-11, 5.4863752e-14, -6.7977724e-17, 0.0),
    10: (0.0100648, -2.7456855e-05, 2.9923015e-08, -1.2625903e-11, 7.8697155e-15, -2.8033384e-17, 0.0),
}  # fmt: skip


def rows(d6, d8, d10, d14, d17, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (374.6965, 6.8961, (1.491, 57.56)),  # 1: stop
        (57.3032, 15.8252, None),
        (271.8534, 2.3325, (1.79952, 42.22)),
        (23.3211, 13.3559, None),
        (-57.7555, 1.6834, (1.48749, 70.23)),  # 5
        (50.2088, d6, None),
        (155.6179, 5.3635, (1.834, 37.16)),
        (-80.811, d8, None),
        (79.8254, 3.8537, (1.491, 57.56)),
        (41.5082, d10, None),  # 10
        (52.2743, 6.0745, (1.713, 53.87)),
        (-151.4328, 0.7136, None),
        (52.577, 3.5403, (1.76182, 26.52)),
        (139.8193, d14, None),
        (-84.2803, 1.4299, (1.713, 53.87)),  # 15
        (24.7437, 3.7486, (1.48749, 70.23)),
        (-79.9426, d17, None),
        (49.7453, 1.1561, (1.72825, 28.46)),
        (24.4319, 0.7401, None),
        (42.7258, 6.0939, (1.48749, 70.23)),  # 20
        (-14.8103, 1.4806, (1.834, 37.16)),
        (-65.8908, 1.6083, None),
        (-46.5271, 1.5313, (1.834, 37.16)),
        (95.0033, 5.0693, (1.497, 81.54)),
        (-28.7469, 0.2028, None),  # 25
        (110.307, 7.3966, (1.497, 81.54)),
        (-27.0432, d27, None),
        (52.389, 4.3139, (1.7859, 44.2)),
        (-357.7293, 13.1155, None),
        (0.0, 25.8602, (1.51633, 64.14)),  # 30
        (0.0, d31, None),
    ]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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
for position, (focal, f_number, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
