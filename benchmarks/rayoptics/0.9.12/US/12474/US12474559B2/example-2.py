"""US12474559B2/example-2: microscope objective, 15 elements, 8 mm, NA 1.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d14
    1: (17.6, 1.2),
    2: (17.6, 1.3),
    3: (17.6, 1.41),
}


def rows(d14):
    """Radius (0 is flat), thickness, index."""
    return [
        (15.0939, 3.6, 1.90265),  # 1
        (33.2658, 3.9, 1.48749),
        (8.4881, 7.2, None),
        (-11.0936, 2.0, 1.73211),
        (51.7642, 4.95, 1.49782),  # 5
        (-11.6946, 0.2, None),
        (35.3961, 5.4, 1.433852),
        (-12.1897, 1.1, 1.83481),
        (-64.1476, d14, None),
        (28.4525, 6.4, 1.43425),  # 10
        (-15.2502, 1.2, 1.552981),
        (23.2638, 5.7, 1.49782),
        (-28.6744, 0.3, None),
        (36.7883, 1.1, 1.6968),
        (16.9703, 6.0, 1.433852),  # 15
        (-31.67, 0.2, None),
        (14.366, 4.2, 1.49782),
        (238.8473, 0.2, None),
        (7.5676, 3.5, 1.59319),
        (12.0414, 0.2, None),  # 20
        (5.2189, 3.75, 2.16121),
        (1.4415, 0.8, 1.458504),
        (0.0, 0.53892, None),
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
