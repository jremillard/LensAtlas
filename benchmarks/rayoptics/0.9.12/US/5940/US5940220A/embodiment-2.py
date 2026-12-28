"""US5940220A/embodiment-2: microscope objective, 15 elements, 3.33 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d11, d15
    1: (4.662, 1.07, 9.58),
    2: (4.662, 3.2, 7.45),
    3: (4.662, 6.02, 4.63),
}


def rows(d11, d15):
    """Radius (0 is flat), thickness, index."""
    return [
        (46.781, 1.1, 1.5186),  # 1
        (4.202, 2.45, 1.62004),
        (-15.134, 1.0, 1.5186),
        (9.343, 3.25, None),
        (-4.971, 2.35, 1.60342),  # 5
        (13.774, 7.0, 1.43385),
        (-9.733, d15, None),
        (50.069, 3.5, 1.49782),
        (-9.292, 1.2, 1.6968),
        (16.261, 3.2, 1.56384),  # 10
        (-31.22, d11, None),
        (30.244, 3.8, 1.43385),
        (-16.53, 1.1, 1.57501),
        (27.666, 3.4, 1.49782),
        (-28.808, 0.2, None),  # 15
        (25.366, 1.3, 1.54814),
        (11.594, 4.8, 1.49782),
        (-57.931, 0.2, None),
        (10.199, 2.95, 1.49782),
        (23.165, 0.2, None),  # 20
        (7.414, 6.07, 1.713),
        (8.624, 3.11614, None),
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
