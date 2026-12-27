"""US11947093B2/example-8: zoom lens, 23 elements, 8.279 to 227.77 mm, f/1.85 to 3.46. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, d8, d17, d20, d26, d29, d41
    1: (8.279, 1.85, 1.188, 66.27, 6.719, 0.793, 31.112, 4.447),
    2: (159.378, 2.42, 61.077, 3.204, 1.306, 9.383, 31.112, 4.447),
    3: (11.832, 2.65, 1.188, 66.27, 6.719, 27.73, 1.908, 6.717),
    4: (227.77, 3.46, 61.077, 3.204, 1.306, 36.32, 1.908, 6.717),
}


def rows(d8, d17, d20, d26, d29, d41):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (598.32164, 2.4, (1.8789, 29.74)),  # 1
        (95.93678, 1.5, None),
        (101.85047, 10.853, (1.437, 95.1)),
        (-241.28689, 0.12, None),
        (93.09653, 8.5, (1.55032, 75.5)),  # 5
        (-2777.57598, 0.12, None),
        (75.31954, 6.25, (1.76385, 48.49)),
        (212.31272, d8, None),
        (183.5898, 0.82, (2.00101, 29.13)),
        (18.44862, 5.35, None),  # 10
        (-2704.35537, 0.7, (1.87093, 40.91)),
        (126.87916, 1.625, None),
        (-302.97421, 5.275, (1.87698, 21.15)),
        (-19.94075, 0.75, (1.87289, 40.71)),
        (89.19716, 0.671, None),  # 15
        (33.7245, 2.213, (1.80952, 26.89)),
        (82.32188, d17, None),
        (-32.35067, 0.75, (1.9, 32.78)),
        (41.1378, 2.073, (1.98613, 16.48)),
        (-686.17371, d20, None),  # 20
        (0.0, 2.011, None),  # 21: stop
        (-186.83443, 2.5, (1.80287, 41.36)),
        (-43.84361, 0.12, None),
        (60.22553, 5.8, (1.64105, 59.45)),
        (-33.46163, 0.92, (1.954, 20.92)),  # 25
        (-73.04711, d26, None),
        (306.14881, 3.76, (1.57975, 40.05)),
        (-40.36033, 2.0, (1.78566, 49.43)),
        (89.87341, d29, None),
        (64.8108, 7.0, (1.64138, 34.22)),  # 30
        (-93.29023, 0.303, None),
        (43.55345, 5.782, (1.51599, 53.21)),
        (-145.96456, 1.0, None),
        (-320.06555, 4.634, (1.7702, 50.98)),
        (-112.96411, 1.395, (1.84176, 43.03)),  # 35
        (32.17006, 2.327, None),
        (48.66311, 8.361, (1.52054, 78.37)),
        (-25.18756, 1.2, (1.78438, 26.18)),
        (-212.95032, 0.12, None),
        (54.87705, 3.617, (1.70295, 56.35)),  # 40
        (-167.86363, d41, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 5.512, None),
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
