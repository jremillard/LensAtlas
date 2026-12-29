"""US9383566B2/table-3: microscope zoom lens, 17 elements, 46.3 to 629.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # entrance pupil diameter (printed for the strongest magnification), d14, d17, d18, d21
    1: (14.0, 2.424, 1.0, 1.0, 85.232),
    2: (14.0, 43.53, 20.0, 20.45, 5.676),
    3: (14.0, 83.838, 1.0, 1.157, 3.66),
}


def rows(d14, d17, d18, d21):
    """Radius (0 is flat), thickness, index."""
    return [
        (0.0, 80.688, None),  # 1
        (39.2015, 6.8, 1.497),
        (-20.0397, 2.25, 1.72047),
        (-55.7616, 0.5, None),
        (27.6094, 6.3, 1.72342),  # 5
        (-27.6091, 1.95, 1.6134),
        (16.4468, 51.815, None),
        (0.0, 13.547, None),
        (110.25, 1.8, 1.58913),
        (17.1167, 5.0, 1.51742),  # 10
        (-37.8129, 0.5, None),
        (110.23, 3.5, 1.80518),
        (-45.0035, 2.0, 1.738),
        (50.9481, d14, None),
        (45.5048, 1.8, 1.74),  # 15
        (18.7325, 4.024, 1.56883),
        (-36.6004, d17, None),
        (0.0, d18, None),
        (36.6004, 4.024, 1.56883),
        (-18.7324, 1.8, 1.74),  # 20
        (-45.5048, d21, None),
        (-17.2629, 1.1, 1.741),
        (41.6569, 2.601, None),
        (15.4354, 2.8, 1.834),
        (-10.4843, 1.1, 1.741),  # 25
        (12.3165, 1.3, None),
        (97.1448, 1.1, 1.72047),
        (17.7228, 2.5, 1.48749),
        (-14.0024, 44.908, None),
        (0.0, -0.11481, None),  # 30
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
    out[f"f_{position}"] = float(build(rows(*spaces), epd).fl_obj)
print(json.dumps(out))
