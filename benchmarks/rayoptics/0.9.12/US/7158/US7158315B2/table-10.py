"""US7158315B2/table-10: zoom lens, 17 elements, 71.4 to 294 mm, f/4.1 to 5.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20

POSITIONS = {  # focal length, F-number, d5, d12, d30
    1: (71.4, 4.1, 2.0, 32.45495, 40.625648),
    2: (134.9, 4.28, 31.41839, 19.43707, 47.412521),
    3: (294.0, 5.79, 42.84564, 2.0, 80.627046),
}


def rows(d5, d12, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (485.2517, 3.3856, (1.51633, 64.14)),  # 1
        (-485.2517, 16.01875, None),
        (74.6948, 2.5, (1.761821, 26.52)),
        (50.2473, 8.5338, (1.48749, 70.23)),
        (-397.6433, d5, None),  # 5
        (-445.5319, 1.4, (1.772499, 49.6)),
        (121.5057, 1.7612, None),
        (-139.8007, 1.4, (1.772499, 49.6)),
        (31.4033, 4.4544, (1.84666, 23.78)),
        (195.169, 2.3037, None),  # 10
        (-63.002, 1.4, (1.772499, 49.6)),
        (863.7974, d12, None),
        (209.2396, 3.4957, (1.733997, 51.47)),
        (-78.5539, 0.2, None),
        (53.301, 6.1013, (1.496999, 81.54)),  # 15
        (-47.6905, 1.4, (1.800999, 34.97)),
        (743.9564, 0.2, None),
        (31.2964, 4.0974, (1.603112, 60.64)),
        (86.8951, 12.4001, None),
        (0.0, 1.0, None),  # 20: stop
        (67.3937, 1.3, (1.84666, 23.78)),
        (26.7354, 5.4922, (1.48749, 70.23)),
        (-88.9999, 5.5185, None),
        (1974.4906, 3.7052, (1.761821, 26.52)),
        (-26.6771, 1.2, (1.772499, 49.6)),  # 25
        (26.6771, 3.2607, None),
        (29.4872, 3.9533, (1.639799, 34.47)),
        (-93.8522, 2.2384, None),
        (-21.946, 1.2, (1.772499, 49.6)),
        (-59.2566, d30, None),  # 30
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
