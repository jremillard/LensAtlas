"""US8339712B2/table-1: zoom lens, 17 elements, 81.6 to 392 mm, f/4.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, d5, d13, d18, d21, d26, d29
    1: (81.6, 4.6, 4.81, 70.2, 3.99, 36.42, 8.55, 55.56),
    2: (200.0, 5.4, 34.24, 31.01, 13.75, 20.56, 9.74, 70.22),
    3: (392.0, 5.8, 49.46, 2.0, 27.54, 15.83, 2.0, 82.69),
}


def rows(d5, d13, d18, d21, d26, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (179.636, 2.5, (1.834, 37.2)),  # 1
        (74.9086, 10.0, (1.49782, 82.6)),
        (-1035.68, 0.2, None),
        (79.3505, 9.0, (1.49782, 82.6)),
        (-556.1685, d5, None),  # 5
        (133.4658, 4.8, (1.78472, 25.7)),
        (-77.0017, 1.8, (1.8044, 39.6)),
        (123.6346, 4.0, None),
        (-175.3368, 1.7, (1.64, 60.1)),
        (37.3811, 3.5, (1.72825, 28.5)),  # 10
        (60.8225, 5.2, None),
        (-91.0525, 2.0, (1.795, 45.3)),
        (433.3106, d13, None),
        (73.1265, 5.5, (1.5168, 64.1)),
        (-83.8137, 0.2, None),  # 15
        (61.0089, 6.0, (1.5168, 64.1)),
        (-145.1031, 2.0, (1.80518, 25.4)),
        (209.2002, d18, None),
        (-72.8028, 2.0, (1.48749, 70.5)),
        (-154.907, 2.0, None),  # 20
        (0.0, d21, None),  # 21: stop
        (121.3551, 4.0, (1.48749, 70.5)),
        (-103.9676, 0.1, None),
        (48.3824, 6.0, (1.48749, 70.5)),
        (-47.3576, 1.2, (1.834, 37.2)),  # 25
        (-522.9009, d26, None),
        (1784.6923, 3.7, (1.80518, 25.4)),
        (-30.0632, 1.1, (1.795, 45.3)),
        (39.3186, d29, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
