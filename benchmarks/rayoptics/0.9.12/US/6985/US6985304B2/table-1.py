"""US6985304B2/table-1: zoom lens, 7 elements, 4.98 to 9.96 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6

POSITIONS = {  # focal length, F-number, d5, d12, d14; F/4 is assumed, no result depends on it
    1: (4.98, 4.0, 18.4, 1.5, 5.022032),
    2: (7.04, 4.0, 8.48, 3.81, 5.016028),
    3: (9.96, 4.0, 1.5, 7.12, 4.981312),
}


def rows(d5, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (22.753, 1.2, (1.834, 37.34)),  # 1
        (8.014, 3.1, None),
        (-30.623, 1.0, (1.63854, 55.45)),
        (8.321, 4.2, (1.834, 37.34)),
        (-87.838, d5, None),  # 5
        (0.0, 0.5, None),  # 6: stop
        (5.355, 2.6, (1.7433, 49.22)),
        (-26.306, 1.8, None),
        (-4.124, 1.0, (1.84666, 23.78)),
        (8.249, 0.6, None),  # 10
        (-165.952, 1.8, (1.7433, 49.22)),
        (-5.217, d12, None),
        (21.791, 2.3, (1.7859, 43.93)),
        (-20.078, d14, None),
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
