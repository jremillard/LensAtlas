"""US7903343B2/example-2: zoom lens, 7 elements, 26.25 to 8.75 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, d3, d8, d9, d12; F/4 is assumed, no result depends on it
    1: (26.25, 4.0, 26.75, 7.75, 3.66, -5.793541),
    2: (8.75, 4.0, 0.59, 13.15, 37.19, -18.590975),
}

CONICS = {7: -3.0, 8: -3.0}  # by surface


def rows(d3, d8, d9, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (300.0, 1.3, (1.7552, 27.6)),  # 1
        (36.0, 6.3, (1.6223, 53.2)),
        (-31.73, d3, None),
        (48.5, 1.5, (1.80518, 25.3)),
        (25.0, 9.3, (1.62041, 60.1)),  # 5
        (-80.0, 0.3, None),
        (39.0, 4.6, (1.6935, 53.4)),
        (-217.75, d8, None),
        (0.0, d9, None),  # 9: stop
        (-33.49, 3.8, (1.80518, 25.3)),  # 10
        (-16.0, 1.2, (1.6223, 53.2)),
        (31.0, d12, None),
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
        if number in CONICS:
            sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=CONICS[number])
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
