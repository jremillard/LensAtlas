"""US5532878A/embodiment-1: microscope objective, 14 elements, 2.67 mm, NA 1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d8, d15
    1: (6.408, 0.4, 1.725),
    2: (6.408, 1.35, 0.775),
    3: (6.408, 1.725, 0.4),
}


def rows(d8, d15):
    """Radius (0 is flat), thickness, index."""
    return [
        (6.864, 2.35, 1.6165),  # 1
        (-10.914, 2.4, 1.6968),
        (4.661, 2.1, None),
        (-3.921, 5.7, 1.52682),
        (39.358, 4.8, 1.49782),  # 5
        (-7.908, d15, None),
        (-34.838, 0.9, 1.64831),
        (19.32, 6.1, 1.43388),
        (-7.457, 1.85, 1.744),
        (-12.853, 0.1, None),  # 10
        (15.78, 5.6, 1.43388),
        (-18.742, 1.1, 1.61266),
        (-56.528, d8, None),
        (9.973, 6.5, 1.49782),
        (-17.206, 0.9, 1.67163),  # 15
        (42.378, 0.1, None),
        (6.9, 2.75, 1.49782),
        (16.706, 0.05, None),
        (3.267, 3.15, 1.90265),
        (1.261, 0.85, 1.45847),  # 20
        (0.0, 0.2332, None),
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
