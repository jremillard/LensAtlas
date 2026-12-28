"""US5940220A/embodiment-1: microscope objective, 13 elements, 3.33 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d11, d15
    1: (4.662, 0.7, 22.0),
    2: (4.662, 2.7, 20.0),
    3: (4.662, 5.3, 17.4),
}


def rows(d11, d15):
    """Radius (0 is flat), thickness, index."""
    return [
        (-10.618, 1.0, 1.5186),  # 1
        (7.989, 1.8, 1.6727),
        (-32.962, 1.0, 1.58913),
        (22.637, d15, None),
        (30.112, 3.5, 1.43388),  # 5
        (-9.87, 1.2, 1.713),
        (14.212, 3.2, 1.56384),
        (-25.445, d11, None),
        (38.111, 3.7, 1.43388),
        (-14.602, 1.2, 1.60342),  # 10
        (26.068, 3.3, 1.49782),
        (-32.474, 0.2, None),
        (18.834, 1.3, 1.52682),
        (10.136, 5.0, 1.49782),
        (-63.019, 0.2, None),  # 15
        (11.54, 2.9, 1.49782),
        (38.885, 0.2, None),
        (7.107, 6.0, 1.713),
        (7.604, 3.087, None),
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
