"""US9958660B2/table-7: microscope relay lens, 16 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, object distance, d14, d20, d22
    1: (1.0, 63.796, 5.133, 28.58, 32.378),
    2: (1.0, 76.974, 12.793, 16.33, 23.79),
    3: (1.0, 63.301, 52.378, 2.183, 12.025),
}


def rows(d14, d20, d22):
    """Radius (0 is flat), thickness, index."""
    return [
        (98.616, 3.2, 1.755),  # 1
        (31.39, 9.0, 1.603),
        (-48.806, 1.0, None),
        (55.86, 6.0, 1.603),
        (-55.86, 2.8, 1.738),  # 5
        (164.406, d22, None),
        (44.483, 3.5, 1.43875),
        (8115.61, d20, None),
        (0.0, 3.2, 1.738),
        (-20.648, 1.5, 1.59522),  # 10
        (42.278, 1.532, None),
        (-30.155, 1.5, 1.741),
        (52.382, 3.0, 1.755),
        (46.096, d14, None),
        (0.0, 2.5, 1.738),  # 15
        (31.656, 7.0, 1.43875),
        (-31.656, 0.5, None),
        (41.888, 5.5, 1.43875),
        (-50.273, 0.3, None),
        (33.22, 5.0, 1.43875),  # 20
        (0.0, 33.0, None),
        (0.0, 34.0, None),
        (-13.682, 5.5, 1.755),
        (-107.961, 10.0, 1.603),
        (-28.324, 2.5, None),  # 25
        (-58.102, 6.5, 1.43875),
        (-26.891, -90.429, None),
        (0.0, -0.00356, None),
    ]


def build(table, epd, distance):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (epd, distance, *spaces) in POSITIONS.items():
    out[f"m_{position}"] = abs(float(build(rows(*spaces), epd, distance).m))
print(json.dumps(out))
