"""US8482862B2/example-5: microscope zoom lens, 14 elements, 50.4 to 806.4 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d12, d13, d18
    1: (3.18383, 1.6437, 51.9085, 61.5685, 2.5104),
    2: (11.3109, 40.851, 12.7012, 35.2907, 28.7882),
    3: (19.2504, 52.8087, 0.7435, 3.2384, 60.8405),
}


def rows(d5, d12, d13, d18):
    """Radius (0 is flat), thickness, index."""
    return [
        (53.8702, 3.0654, 1.83481),  # 1
        (31.6153, 3.2177, 1.49782),
        (-228.38, 0.15, None),
        (28.7188, 1.8757, 1.49782),
        (35.1807, d5, None),  # 5
        (-115.122, 1.0, 1.804),
        (14.6475, 2.3715, None),
        (-35.7682, 1.0, 1.804),
        (109.2343, 0.15, None),
        (26.3386, 2.8565, 1.738),  # 10
        (-28.2457, 1.0715, 1.5924),
        (-55.9329, d12, None),
        (0.0, d13, None),
        (144.2578, 5.0, 1.56907),
        (-106.328, 2.7622, None),  # 15
        (82.6294, 5.0, 1.738),
        (29.5478, 2.9283, 1.56907),
        (-88.9623, d18, None),
        (-77.9499, 1.0, 1.67),
        (27.0867, 2.1691, 1.749505),  # 20
        (95.2686, 8.0, None),
        (212.0, 3.0, 1.49782),
        (-65.1, 2.0, 1.57501),
        (-150.0, 2.0, None),
        (0.0, 22.0, 1.56883),  # 25
        (0.0, 183.44521, None),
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
