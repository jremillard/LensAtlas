"""US8482862B2/example-4: microscope zoom lens, 15 elements, 60 to 1320 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # entrance pupil diameter, d5, d11, d12, d17
    1: (3.33704, 2.0203, 54.9548, 61.5439, 1.9831),
    2: (12.9923, 41.1667, 15.8085, 38.5006, 25.0264),
    3: (25.1381, 54.2305, 2.7446, 2.7589, 60.7681),
}


def rows(d5, d11, d12, d17):
    """Radius (0 is flat), thickness, index."""
    return [
        (81.5794, 1.0, 1.83481),  # 1
        (39.4084, 3.2238, 1.49782),
        (287.8836, 0.15, None),
        (50.0571, 3.2788, 1.49782),
        (-322.0492, d5, None),  # 5
        (-61.7273, 1.0, 1.90265),
        (25.1793, 1.6364, None),
        (-48.592, 1.2135, 1.48749),
        (19.111, 2.9464, 1.738),
        (-21.6847, 1.0, 1.67),  # 10
        (196.2649, d11, None),
        (0.0, d12, None),
        (76.1594, 2.2658, 1.49782),
        (-92.984, 0.15, None),
        (50.9968, 5.7558, 1.720467),  # 15
        (23.5607, 2.9688, 1.49782),
        (-142.8948, d17, None),
        (-78.5974, 1.6409, 1.56883),
        (103.7739, 7.274, None),
        (21.4911, 6.0, 1.5927),  # 20
        (174.2473, 6.0, 1.788),
        (19.5467, 7.0, None),
        (212.0, 3.0, 1.49782),
        (-65.1, 2.0, 1.57501),
        (-150.0, 2.0, None),  # 25
        (0.0, 22.0, 1.56883),
        (0.0, 183.62949, None),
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
