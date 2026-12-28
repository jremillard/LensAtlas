"""US7072119B2/numerical-data-4: microscope zoom lens, 15 elements, 54 to 864 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d10, d13, d18
    1: (2.6999, 0.368, 29.982, 29.478, 9.218),
    2: (17.999, 27.168, 3.182, 27.569, 11.126),
    3: (43.18, 29.776, 0.574, -0.255, 38.951),
}


def rows(d5, d10, d13, d18):
    """Radius (0 is flat), thickness, index."""
    return [
        (51.4154, 4.0083, 1.43875),  # 1
        (-46.1254, 2.0, 1.68893),
        (-139.727, 0.25, None),
        (52.2809, 2.1703, 1.603),
        (0.0, d5, None),  # 5
        (63.3929, 3.5049, 1.7847),
        (-19.3362, 1.5103, 1.741),
        (16.1879, 1.3419, None),
        (-18.7999, 1.8, 1.755),
        (95.7422, d10, None),  # 10
        (-213.202, 1.8, 1.834),
        (0.0, 1.0, None),
        (0.0, d13, None),
        (277.7207, 1.8148, 1.56907),
        (-60.8805, 0.2, None),  # 15
        (71.4519, 0.968, 1.834),
        (38.4312, 2.686, 1.43875),
        (-65.9166, d18, None),
        (-123.656, 1.5, 1.76182),
        (-73.6322, 1.4, 1.741),  # 20
        (2395.896, 30.0, None),
        (37.966, 3.0, 1.51742),
        (134.562, 2.08, None),
        (31.192, 3.5, 1.48749),
        (340.249, 2.0, 1.58267),  # 25
        (24.76, 22.0, None),
        (0.0, 100.0, 1.51633),
        (0.0, 0.0, None),
        (0.0, 65.0, 1.56883),
        (0.0, 53.2061, None),  # 30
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
