"""US7889439B2/table-17: zoom lens, 13 elements, 30 to 107.089 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d10, d23, d29; F/4 is assumed, no result depends on it
    1: (29.9999, 4.0, 2.0, 10.216, 17.9247, 0.487116),
    2: (66.4434, 4.0, 21.653, 5.1472, 24.0759, 0.484199),
    3: (107.0887, 4.0, 27.9021, 1.5, 30.738, 0.480698),
}


def rows(d5, d10, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (273.7117, 0.95, (1.834, 37.16)),  # 1
        (55.6806, 3.0, (1.49782, 82.52)),
        (-68.2296, 4.57, None),
        (40.7804, 2.21, (1.49782, 82.52)),
        (389.8809, d5, None),  # 5
        (-37.6582, 1.92, (1.84666, 23.78)),
        (-13.8724, 0.8, (1.56384, 60.66)),
        (24.1738, 1.69, None),
        (-13.0806, 0.8, (1.62041, 60.29)),
        (-322.7438, d10, None),  # 10
        (0.0, 0.5, None),  # 11: stop
        (48.0311, 2.08, (1.497, 81.54)),
        (-33.861, 0.1, None),
        (26.7689, 3.28, (1.603, 65.44)),
        (-12.8497, 0.8, (1.80384, 33.89)),  # 15
        (339.1966, 0.1, None),
        (14.2282, 2.7, (1.618, 63.33)),
        (-74.4328, 6.7, None),
        (-60.3246, 0.8, (1.83481, 42.71)),
        (6.9024, 3.5, (1.62004, 36.26)),  # 20
        (-15.8495, 1.2, None),
        (-8.8529, 1.2, (1.788, 47.37)),
        (-16.7933, d23, None),
        (0.0, 1.0, (1.5168, 64.12)),
        (0.0, 1.5, None),  # 25
        (0.0, 1.87, (1.5168, 64.12)),
        (0.0, 0.4, None),
        (0.0, 0.7, (1.5168, 64.12)),
        (0.0, d29, None),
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
