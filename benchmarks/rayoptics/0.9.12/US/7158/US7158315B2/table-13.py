"""US7158315B2/table-13: zoom lens, 17 elements, 71.4 to 294 mm, f/3.99 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, d5, d12, d30
    1: (71.4, 3.99, 2.06047, 27.97643, 55.738059),
    2: (134.9, 4.07, 33.56902, 18.33799, 57.285035),
    3: (294.0, 5.8, 45.0369, 2.0, 87.737381),
}


def rows(d5, d12, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (435.2356, 3.5738, (1.51633, 64.14)),  # 1
        (-435.2356, 13.51363, None),
        (65.0718, 2.5, (1.761821, 26.52)),
        (44.2697, 9.2741, (1.48749, 70.23)),
        (-463.128, d5, None),  # 5
        (-312.433, 1.4, (1.772499, 49.6)),
        (89.0862, 1.9706, None),
        (-89.6775, 1.4, (1.772499, 49.6)),
        (27.3391, 4.2567, (1.84666, 23.78)),
        (234.4984, 1.8028, None),  # 10
        (-63.7183, 1.4, (1.772499, 49.6)),
        (421.2241, d12, None),
        (128.9757, 3.6394, (1.743198, 49.34)),
        (-65.2871, 0.2, None),
        (45.1211, 6.2141, (1.496999, 81.54)),  # 15
        (-34.9173, 1.4, (1.80384, 33.89)),
        (179.4381, 0.2, None),
        (28.1967, 3.1441, (1.58913, 61.13)),
        (51.4191, 3.2906, None),
        (61.2265, 1.3, (1.84666, 23.78)),  # 20
        (41.2033, 4.3881, (1.48749, 70.23)),
        (-71.4444, 3.0, None),
        (2400.8873, 2.8952, (1.805181, 25.42)),
        (-34.5253, 1.2, (1.762001, 40.1)),
        (43.6975, 3.0, None),  # 25
        (0.0, 10.7331, None),  # 26: stop
        (109.9589, 2.6855, (1.647689, 33.79)),
        (-56.7968, 1.643, None),
        (-21.1003, 1.2, (1.719995, 50.23)),
        (-54.1165, d30, None),  # 30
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
