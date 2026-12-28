"""US7072119B2/numerical-data-5: microscope zoom lens, 16 elements, 54 to 864 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d10, d14, d19
    1: (2.7, 0.404, 23.819, 40.413, 0.483),
    2: (17.997, 19.61, 4.614, 22.512, 18.385),
    3: (43.168, 23.433, 0.791, 4.303, 36.593),
}


def rows(d5, d10, d14, d19):
    """Radius (0 is flat), thickness, index."""
    return [
        (62.9444, 3.7346, 1.43875),  # 1
        (-46.3547, 1.8217, 1.68893),
        (-180.974, 0.25, None),
        (33.7155, 2.8449, 1.56907),
        (0.0, d5, None),  # 5
        (52.1293, 3.2408, 1.7847),
        (-29.0932, 1.3025, 1.741),
        (19.2144, 2.1443, None),
        (-60.3387, 1.8, 1.755),
        (556.9835, d10, None),  # 10
        (-15.2124, 1.4, 1.788),
        (22.7388, 1.4606, 1.68893),
        (130.3733, 3.0, None),
        (0.0, d14, None),
        (107.7266, 2.2666, 1.56907),  # 15
        (-36.2893, 0.2, None),
        (40.7491, 1.6709, 1.834),
        (23.1439, 2.7546, 1.43875),
        (-97.7421, d19, None),
        (-55.2552, 1.6731, 1.68893),  # 20
        (-28.8866, 1.3157, 1.741),
        (-579.261, 30.0, None),
        (37.966, 3.0, 1.51742),
        (134.562, 2.08, None),
        (31.192, 3.5, 1.48749),  # 25
        (340.249, 2.0, 1.58267),
        (24.76, 22.0, None),
        (0.0, 100.0, 1.51633),
        (0.0, 0.0, None),
        (0.0, 65.0, 1.56883),  # 30
        (0.0, 53.2061, None),
        (0.0, 0.0, None),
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
