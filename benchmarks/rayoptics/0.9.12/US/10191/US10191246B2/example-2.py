"""US10191246B2/example-2: zoom lens, 15 elements, 32.97 to 62.32 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d3, d11, d21, d25, d29
    1: (32.97, 4.12, 0.6, 13.28, 1.93, 2.01, -0.005455),
    2: (45.33, 4.12, 7.62, 6.4, 3.3, 13.31, -0.008156),
    3: (62.32, 4.12, 22.71, 1.44, 4.87, 22.44, -0.004549),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    6: (-0.25888278, -1.7389837e-08, -1.9597758e-06, 5.8802576e-08, 7.9457353e-08, -1.6583562e-08, 1.2622025e-09, -1.2825924e-11, -3.7046301e-12, 2.519676e-13, -1.5032056e-14, 1.15025e-15, -5.0926332e-17, 8.414417e-19),
    15: (1.020754, -2.5098655e-05, -3.2799656e-06, 5.7883139e-07, -4.4686857e-09, -4.6686468e-09, -3.55812e-10, 1.6600757e-10, -1.5302279e-11, 6.7532521e-13, -1.2185754e-13, 2.1490489e-14, -1.5139754e-15, 3.7382788e-17),
    16: (-0.40534519, 1.2006648e-05, -3.4983574e-06, 4.8732222e-07, 1.1773132e-07, -3.2552494e-08, 1.9210944e-09, 2.4177991e-10, -2.5528015e-11, -2.8615796e-12, 5.7036058e-13, -3.218322e-14, 5.8964551e-16, 1.7285526e-18),
    22: (-4.6032473, 2.8056239e-05, 1.9052128e-07, -3.6237577e-07, 4.6510292e-08, -1.742815e-10, -1.2392166e-10, -2.7543075e-11, 2.0501976e-12, 1.9906423e-13, -1.9644604e-14, 9.6224091e-17, 2.9255887e-17, -6.5500777e-19),
    23: (-0.47899488, 4.0242261e-05, -2.3351004e-06, 3.1874211e-07, -4.0393713e-08, 3.1850594e-09, 1.9921748e-10, -5.0458294e-11, 1.8396536e-12, 8.2348129e-14, -1.1535724e-14, 1.5495355e-15, -1.1485202e-16, 2.8367919e-18),
}  # fmt: skip


def rows(d3, d11, d21, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (84.6719, 1.72, (1.80518, 25.42)),  # 1
        (50.5979, 7.8385, (1.883, 40.76)),
        (154.3548, d3, None),
        (83.1317, 1.35, (1.83481, 42.72)),
        (21.2582, 0.5169, (1.51876, 54.04)),  # 5
        (19.2675, 12.5504, None),
        (-74.4421, 1.5754, (1.51823, 58.9)),
        (36.1088, 5.2849, (1.85478, 24.8)),
        (-263.4947, 8.1268, None),
        (-40.0605, 1.1994, (1.65412, 39.62)),  # 10
        (-98.9022, d11, None),
        (22.051, 6.4301, (1.43875, 94.66)),
        (-51.1808, 2.1645, None),
        (0.0, 3.8746, None),  # 14: stop
        (-177.9387, 1.9493, (1.73077, 40.5)),  # 15
        (272.5702, 2.3888, None),
        (0.0, 1.4815, (1.71736, 29.52)),
        (52.3113, 3.696, None),
        (51.4436, 1.5391, (1.55032, 75.5)),
        (24.1448, 10.2048, (1.497, 81.54)),  # 20
        (-20.6451, d21, None),
        (66.6515, 4.3269, (1.51633, 64.06)),
        (46.1586, 12.0443, None),
        (-22.0672, 1.2, (1.58144, 40.77)),
        (-87.9585, d25, None),  # 25
        (-151.7991, 6.0143, (1.881, 40.14)),
        (-51.1437, 25.6352, None),
        (0.0, 3.25, (1.5168, 64.2)),
        (0.0, d29, None),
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
