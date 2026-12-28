"""US8416506B2/example-6: zoom lens, 21 elements, 71.4 to 196 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27

POSITIONS = {  # focal length, F-number, d7, d15, d20, d22, d38
    1: (71.4, 2.89, 2.054, 25.896, 5.289, 19.899, 53.787),
    2: (135, 2.89, 23.103, 13.196, 12.53, 4.308, 53.787),
    3: (196, 2.89, 30.776, 2.011, 16.871, 3.48, 53.787),
}


def rows(d7, d15, d20, d22, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (381.302, 2.5, (1.795041, 28.69)),  # 1
        (106.425, 8.8, (1.49782, 82.52)),
        (-1149.1256, 0.1, None),
        (98.2127, 8.5, (1.49782, 82.52)),
        (-1919.418, 0.1, None),  # 5
        (66.6347, 8.5, (1.49782, 82.52)),
        (293.0617, d7, None),
        (228.7827, 2.1, (1.816, 46.62)),
        (33.2041, 10.0, None),
        (-117.4258, 2.1, (1.48749, 70.41)),  # 10
        (37.996, 6.2, (1.84666, 23.78)),
        (287.5696, 4.2, None),
        (-53.8038, 3.3, (1.805181, 25.43)),
        (-38.973, 2.1, (1.816, 46.62)),
        (-2687.3318, d15, None),  # 15
        (-1365.0388, 3.8, (1.743997, 44.78)),
        (-93.5331, 0.1, None),
        (77.7004, 2.4, (1.84666, 23.78)),
        (47.761, 8.8, (1.603001, 65.46)),
        (-130.8829, d20, None),  # 20
        (-90.0052, 2.5, (1.84666, 23.78)),
        (-222.5672, d22, None),
        (156.581, 3.8, (1.49782, 82.52)),
        (-223.4996, 0.1, None),
        (48.3764, 4.0, (1.49782, 82.52)),  # 25
        (104.4479, 6.6, None),
        (0.0, 15.4, None),  # 27: stop
        (629.9782, 3.8, (1.72825, 28.46)),
        (-55.448, 1.6, (1.57957, 53.71)),
        (55.4345, 4.0, None),  # 30
        (482.0258, 1.6, (1.8044, 39.57)),
        (58.8315, 4.0, None),
        (182.5454, 5.0, (1.49782, 82.52)),
        (-61.2108, 0.1, None),
        (40.0944, 6.5, (1.49782, 82.52)),  # 35
        (-880.4337, 4.75, None),
        (-53.2131, 2.0, (1.85026, 32.35)),
        (-148.8412, d38, None),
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
