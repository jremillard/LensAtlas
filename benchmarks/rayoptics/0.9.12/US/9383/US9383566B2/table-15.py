"""US9383566B2/table-15: microscope zoom lens, 17 elements, 38.2 to 518.9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # entrance pupil diameter (printed for the strongest magnification), d14, d17, d18, d21
    1: (10.0, 2.424, 1.0, 1.0, 85.232),
    2: (10.0, 30.866, 20.0, 26.82, 11.969),
    3: (10.0, 83.838, 1.0, 1.157, 3.66),
}


def rows(d14, d17, d18, d21):
    """Radius (0 is flat), thickness, index."""
    return [
        (0.0, 38.333, None),  # 1
        (27.3862, 4.444, 1.43875),
        (-11.4894, 0.889, 1.51633),
        (-31.6061, 0.444, None),
        (119800.0, 4.444, 1.48749),  # 5
        (-31.1465, 0.889, 1.6134),
        (-151.4758, 33.881, None),
        (0.0, 13.547, None),
        (110.2, 1.8, 1.58913),
        (17.116, 5.0, 1.51742),  # 10
        (-37.812, 0.5, None),
        (110.2, 3.5, 1.80518),
        (-45.003, 2.0, 1.738),
        (50.948, d14, None),
        (45.504, 1.8, 1.74),  # 15
        (18.7324, 4.0236, 1.56883),
        (-36.6004, d17, None),
        (0.0, d18, None),
        (36.6004, 4.024, 1.56883),
        (-18.7324, 1.8, 1.74),  # 20
        (-45.504, d21, None),
        (-14.9733, 1.1, 1.741),
        (-26.923, 2.601, None),
        (24.4003, 2.8, 1.834),
        (6.3612, 1.1, 1.741),  # 25
        (15.8988, 1.3, None),
        (36.2466, 1.1, 1.72047),
        (-7.695, 2.5, 1.48749),
        (11.4988, 48.606, None),
        (0.0, 0.20218, None),  # 30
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
