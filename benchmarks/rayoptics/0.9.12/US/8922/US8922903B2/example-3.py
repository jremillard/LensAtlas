"""US8922903B2/example-3: zoom lens, 15 elements, 1 to 1.7 mm, f/1.7 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d17, d21, d26, d30
    1: (1.0, 1.7, 0.6657, 0.0121, 0.5933, 0.0357, 0.0828, -0.000073),
    2: (1.304, 1.85, 0.3842, 0.1518, 0.4969, 0.1307, 0.226, -0.000042),
    3: (1.7, 2.0, 0.1445, 0.4562, 0.4002, 0.2881, 0.1007, -0.000136),
}


def rows(d6, d11, d17, d21, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (4.9061, 0.1199, (1.8, 29.84)),  # 1: stop
        (-6.449, 0.1456, None),
        (6.7063, 0.0408, (1.497, 81.61)),
        (0.9373, 0.2138, None),
        (-1.4738, 0.0387, (1.6398, 34.46)),  # 5
        (3.1127, d6, None),
        (2.5885, 0.1606, (1.7725, 49.6)),
        (-2.1635, 0.0043, None),
        (1.1169, 0.2316, (1.618, 63.33)),
        (-1.8419, 0.0398, (1.7552, 27.51)),  # 10
        (5.9409, d11, None),
        (1.1153, 0.1003, (1.7859, 44.2)),
        (2.866, 0.01, None),
        (4.2532, 0.0463, (1.51742, 52.43)),
        (0.5471, 0.1817, None),  # 15
        (-1.0696, 0.0301, (1.70154, 41.24)),
        (-6.3656, d17, None),
        (10.5946, 0.0868, (1.80809, 22.76)),
        (-2.0337, 0.0642, None),
        (0.9453, 0.2148, (1.497, 81.61)),  # 20
        (-7.873, d21, None),
        (1.6706, 0.0471, (1.51742, 52.43)),
        (0.5839, 0.2592, None),
        (-0.768, 0.0292, (1.7847, 26.29)),
        (1.1979, 0.1758, (1.72916, 54.68)),  # 25
        (-0.8943, d26, None),
        (1.1561, 0.1201, (1.7725, 49.6)),
        (-7.4299, 0.3421, None),
        (0.0, 0.623, (1.51633, 64.14)),
        (0.0, d30, None),  # 30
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
print(json.dumps(out))
