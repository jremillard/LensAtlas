"""US6985304B2/embodiment-3: zoom lens, 7 elements, 5.9 to 11.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6

POSITIONS = {  # focal length, F-number, d5, d12, d14; F/4 is assumed, no result depends on it
    1: (5.9, 4.0, 20.81, 2.18, 5.025321),
    2: (8.34, 4.0, 9.5, 4.4, 5.020238),
    3: (11.8, 4.0, 1.5, 7.57, 4.997989),
}


def rows(d5, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.221, 1.1, (1.834, 37.34)),  # 1
        (9.438, 2.8, None),
        (-35.638, 1.0, (1.63854, 55.45)),
        (9.548, 3.8, (1.834, 37.34)),
        (-100.053, d5, None),  # 5
        (0.0, 0.5, None),  # 6: stop
        (5.156, 2.4, (1.7433, 49.22)),
        (-127.076, 1.8, None),
        (-5.504, 1.0, (1.78472, 25.72)),
        (5.05, 0.8, None),  # 10
        (10.318, 1.8, (1.7433, 49.22)),
        (-9.167, d12, None),
        (14.199, 2.0, (1.7433, 49.22)),
        (-62.25, d14, None),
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
