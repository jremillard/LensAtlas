"""US6335833B1/embodiment-2: microscope zoom lens, 14 elements, 63 to 828 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d5, d10, d15
    1: (3.1429, 1.3, 98.383, 2.45),
    2: (10.85, 26.022, 53.308, 22.808),
    3: (41.388, 38.363, 4.082, 59.693),
}


def rows(d5, d10, d15):
    """Radius (0 is flat), thickness, index."""
    return [
        (60.616, 2.8, 1.51633),  # 1
        (-96.81, 0.3, None),
        (97.414, 2.9, 1.48749),
        (-65.374, 2.0, 1.801),
        (383.356, d5, None),  # 5
        (-67.53, 1.76, 1.60311),
        (14.152, 3.45, 1.7552),
        (33.278, 3.7675, None),
        (-90.558, 3.75, 1.6779),
        (49.406, d10, None),  # 10
        (138.499, 1.9, 1.78472),
        (45.715, 2.58, 1.48749),
        (-82.286, 0.275, None),
        (62.538, 1.95, 1.48749),
        (-75.75, d15, None),  # 15
        (-104.855, 1.65, 1.6516),
        (38.0, 1.78, 1.76182),
        (82.527, 5.0, None),
        (40.647, 3.0, 1.52249),
        (190.448, 2.097, None),  # 20
        (35.524, 3.5, 1.48749),
        (0.0, 2.0, 1.57099),
        (26.819, 27.0, None),
        (0.0, 100.0, 1.51633),
        (0.0, 28.5, None),  # 25
        (0.0, 65.0, 1.56883),
        (0.0, 19.6031, None),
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
