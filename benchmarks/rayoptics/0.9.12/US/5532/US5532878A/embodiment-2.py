"""US5532878A/embodiment-2: microscope objective, 14 elements, 2.66 mm, NA 1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d8, d15
    1: (6.384, 0.4, 1.685),
    2: (6.384, 1.37, 0.715),
    3: (6.384, 1.685, 0.4),
}


def rows(d8, d15):
    """Radius (0 is flat), thickness, index."""
    return [
        (6.967, 2.3, 1.6175),  # 1
        (-10.75, 2.35, 1.6968),
        (4.752, 2.05, None),
        (-3.951, 5.75, 1.52682),
        (38.411, 4.75, 1.49782),  # 5
        (-7.908, d15, None),
        (-34.749, 0.9, 1.64831),
        (19.996, 6.1, 1.43388),
        (-7.457, 1.85, 1.744),
        (-12.952, 0.1, None),  # 10
        (15.801, 5.6, 1.43388),
        (-18.228, 1.1, 1.61266),
        (-54.133, d8, None),
        (9.973, 6.5, 1.49782),
        (-17.365, 0.9, 1.67163),  # 15
        (43.097, 0.1, None),
        (6.903, 2.75, 1.49782),
        (16.374, 0.05, None),
        (3.267, 3.15, 1.90265),
        (1.261, 0.85, 1.45847),  # 20
        (0.0, 0.23286, None),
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
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    if position == 2:  # the only setting with a printed focal length
        out[f"f_{position}"] = float(build(rows(*spaces), epd).fl_obj)
print(json.dumps(out))
