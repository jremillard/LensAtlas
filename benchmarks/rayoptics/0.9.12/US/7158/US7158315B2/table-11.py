"""US7158315B2/table-11: zoom lens, 17 elements, 71.4 to 294 mm, f/4.1 to 5.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20

POSITIONS = {  # focal length, F-number, d5, d12, d30
    1: (71.4, 4.1, 2.0, 29.66797, 47.576054),
    2: (134.9, 4.28, 33.62022, 18.37991, 53.664268),
    3: (294.0, 5.79, 46.49954, 2.0, 85.74498),
}


def rows(d5, d12, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (494.116, 3.3593, (1.51633, 64.14)),  # 1
        (-494.116, 16.22141, None),
        (74.6142, 2.5, (1.761821, 26.52)),
        (50.2492, 8.517, (1.48749, 70.23)),
        (-409.6962, d5, None),  # 5
        (-572.2854, 1.4, (1.772499, 49.6)),
        (118.2999, 1.5934, None),
        (-150.1597, 1.4, (1.772499, 49.6)),
        (28.959, 4.2332, (1.84666, 23.78)),
        (159.4762, 2.3641, None),  # 10
        (-56.2166, 1.4, (1.772499, 49.6)),
        (737.8222, d12, None),
        (255.4424, 3.4925, (1.733997, 51.47)),
        (-65.2491, 0.2, None),
        (55.4617, 5.8677, (1.496999, 81.54)),  # 15
        (-42.2335, 1.4, (1.800999, 34.97)),
        (391.1593, 0.2, None),
        (29.8308, 4.2307, (1.603112, 60.64)),
        (109.3078, 9.9568, None),
        (0.0, 1.0, None),  # 20: stop
        (111.2314, 1.3, (1.84666, 23.78)),
        (34.2913, 3.8688, (1.48749, 70.23)),
        (-116.1639, 3.0066, None),
        (131.0022, 2.6204, (1.805181, 25.42)),
        (-42.8081, 1.2, (1.804398, 39.58)),  # 25
        (35.6448, 6.4837, None),
        (44.2831, 3.9886, (1.688931, 31.07)),
        (-53.8284, 2.7522, None),
        (-23.7792, 1.2, (1.772499, 49.6)),
        (-254.9277, d30, None),  # 30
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
