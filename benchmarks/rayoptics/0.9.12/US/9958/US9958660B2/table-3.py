"""US9958660B2/table-3: microscope relay lens, 14 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, object distance, d12, d17, d19
    1: (1.0, 63.278, 3.403, 15.855, 38.414),
    2: (1.0, 75.3, 12.115, 10.392, 23.143),
    3: (1.0, 60.363, 48.585, 2.76, 9.241),
}


def rows(d12, d17, d19):
    """Radius (0 is flat), thickness, index."""
    return [
        (89.031, 3.0, 1.755),  # 1
        (29.158, 9.0, 1.59522),
        (-48.065, 1.0, None),
        (49.109, 6.0, 1.59522),
        (-294.811, 3.0, 1.8081),  # 5
        (113.791, d19, None),
        (27.256, 4.0, 1.48749),
        (249.961, d17, None),
        (-98.85, 3.5, 1.70154),
        (-13.404, 1.4, 1.51633),  # 10
        (29.071, 1.953, None),
        (-15.605, 1.4, 1.48749),
        (23.037, d12, None),
        (50.476, 2.5, 1.8),
        (18.521, 6.5, 1.43875),  # 15
        (-28.342, 0.4, None),
        (24.876, 5.5, 1.59522),
        (-78.025, 30.921, None),
        (0.0, 25.8, None),
        (-17.152, 3.8, 1.7725),  # 20
        (-81.428, 6.8, 1.59522),
        (-23.036, 1.0, None),
        (455.213, 5.2, 1.497),
        (-91.042, -57.132, None),
        (0.0, 0.0, None),  # 25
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
