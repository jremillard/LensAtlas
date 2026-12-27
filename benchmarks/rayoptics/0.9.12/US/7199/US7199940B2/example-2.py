"""US7199940B2/example-2: zoom lens, 16 elements, 9.17 to 86.4 mm, f/2.9 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d12, d19, d24, d27, d31
    1: (9.17, 2.9, 2.8, 30.8768, 6.5581, 5.9883, 3.6766, 1.030311),
    2: (11.85, 3.1, 7.3481, 26.2826, 5.3364, 8.4626, 3.6141, 1.029358),
    3: (40.0, 4.1, 25.4371, 9.4395, 1.9683, 16.9019, 6.8119, 1.016645),
    4: (86.4, 5.5, 31.2435, 2.1507, 1.6177, 32.8851, 5.0128, 0.987173),
}


def rows(d5, d12, d19, d24, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (82.5209, 1.8, (1.84666, 23.78)),  # 1
        (49.833, 6.55, (1.62041, 60.29)),
        (-2162.3403, 0.1, None),
        (37.3675, 5.2, (1.49782, 82.56)),
        (148.7011, d5, None),  # 5
        (345.7589, 1.2, (1.834, 37.16)),
        (10.6448, 5.15, None),
        (-29.4991, 0.9, (1.7725, 49.6)),
        (39.4838, 0.4, None),
        (23.0042, 3.7, (1.84666, 23.78)),  # 10
        (-34.253, 0.9, (1.65844, 50.88)),
        (180.0276, d12, None),
        (35.6811, 1.7, (1.7495, 35.28)),
        (18.411, 2.9, (1.49782, 82.56)),
        (-36.7771, 0.95, None),  # 15
        (0.0, 1.65, None),  # 16: stop
        (14.5358, 4.0, (1.67003, 47.23)),
        (-17.5011, 3.0, (1.79952, 42.22)),
        (17.5011, d19, None),
        (38.2155, 3.0, (1.804, 46.57)),  # 20
        (-29.6242, 0.1, None),
        (13.6535, 4.1, (1.48749, 70.23)),
        (-19.297, 0.9, (1.834, 37.16)),
        (13.2469, d24, None),
        (20.9062, 3.8, (1.804, 46.57)),  # 25
        (-44.998, 0.9, (1.68893, 31.07)),
        (44.998, d27, None),
        (0.0, 1.72, (1.54437, 70.51)),
        (0.0, 0.956, None),
        (0.0, 0.5, (1.5168, 64.2)),  # 30
        (0.0, d31, None),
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
