"""US9383566B2/table-1: microscope zoom lens, 19 elements, 61.1 to 830.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # entrance pupil diameter (printed for the strongest magnification), d14, d17, d18, d21
    1: (15.0, 2.424, 1.0, 1.0, 85.232),
    2: (15.0, 43.53, 20.0, 20.45, 5.676),
    3: (15.0, 83.838, 1.0, 1.157, 3.66),
}


def rows(d14, d17, d18, d21):
    """Radius (0 is flat), thickness, index."""
    return [
        (0.0, 98.141, None),  # 1
        (52.1991, 9.0, 1.497),
        (-34.3313, 4.0, 1.72047),
        (-82.2406, 0.5, None),
        (55.7603, 9.0, 1.72342),  # 5
        (-251.2977, 3.5, 1.6134),
        (36.2202, 67.188, None),
        (0.0, 15.664, None),
        (38.0153, 2.0, 1.72047),
        (17.7201, 4.0, 1.48749),  # 10
        (-47.5765, 0.5, None),
        (120.0, 3.0, 1.8081),
        (-21.9602, 3.47, 1.72047),
        (37.1922, d14, None),
        (46.4387, 1.816, 1.7552),  # 15
        (20.9425, 4.011, 1.56384),
        (-36.2791, d17, None),
        (0.0, d18, None),
        (36.2791, 4.011, 1.56384),
        (-20.9425, 1.816, 1.7552),  # 20
        (-46.4387, d21, None),
        (-22.9648, 2.299, 1.741),
        (41.0097, 4.154, None),
        (17.23, 2.291, 1.834),
        (-11.3752, 1.127, 1.741),  # 25
        (12.9604, 2.0, None),
        (53.3076, 1.124, 1.74),
        (13.5951, 2.811, 1.51633),
        (-32.7286, 0.562, None),
        (14.6817, 3.373, 1.72342),  # 30
        (-15.1827, 1.124, 1.6134),
        (10.7655, 37.958, None),
        (0.0, -0.03647, None),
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
