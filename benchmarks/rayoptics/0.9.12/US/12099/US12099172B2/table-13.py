"""US12099172B2/table-13: nineteen-element zoom at six positions. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618

POSITIONS = {  # focal length, F-number, d5, d14, d17, d19, d26, d31, d33, d35, d37
    1: (72.1, 4.1, 3.5, 27.755, 7.28, 11.46, 20.661, 6.93, 32.383, 5.393, 0.991959),
    2: (200.0, 5.3, 54.231, 5.65, 13.786, 4.954, 22.538, 22.936, 23.941, 18.056, 0.984885),
    3: (388.0, 5.8, 90.245, 1.61, 18.125, 0.615, 3.27, 50.775, 5.961, 31.505, 0.976079),
    4: (65.62, 4.1, 3.5, 27.755, 5.203, 13.536, 22.962, 4.628, 32.383, 5.393, -3.379936),
    5: (135.66, 5.6, 54.231, 5.65, 7.741, 10.999, 32.622, 12.852, 23.941, 18.056, -21.756203),
    6: (181.0, 6.1, 90.245, 1.61, 7.801, 10.938, 31.024, 23.021, 5.961, 31.505, -49.201121),
}


def rows(d5, d14, d17, d19, d26, d31, d33, d35, d37):
    """radius (0 is flat), thickness, (index, Abbe number); surfaces 1 to 37."""
    return [
        (104.176, 6.69, (1.59522, 67.7)),
        (380.855, 0.2, None),
        (97.664, 2.8, (1.834, 37.2)),
        (60.661, 10.97, (1.43875, 95.0)),
        (526.158, d5, None),
        (-306.086, 1.6, (1.881, 40.1)),
        (48.697, 2.0, None),
        (52.215, 4.0, (1.85025, 30.0)),
        (2988.601, 2.0, None),
        (187.409, 3.1, (1.85025, 30.0)),
        (-61.975, 1.2, (1.6516, 58.5)),
        (49.512, 4.0, None),
        (-56.322, 1.2, (1.6968, 55.5)),
        (-782.477, d14, None),
        (0.0, 0.5, None),  # 15: stop
        (46.973, 5.36, (1.43875, 95.0)),
        (-88.408, d17, None),
        (-35.684, 1.5, (1.8919, 37.1)),
        (-68.241, d19, None),
        (-926.897, 4.6, (1.7432, 49.3)),
        (-43.656, 3.69, None),
        (91.191, 5.13, (1.497, 81.6)),
        (-37.058, 1.7, (2.001, 29.1)),
        (-234.678, 0.2, None),
        (127.192, 4.51, (2.001, 29.1)),
        (-1078.467, d26, None),
        (2112.091, 2.71, (1.85478, 24.8)),
        (-98.081, 1.2, (1.788, 47.4)),
        (44.447, 2.0, None),
        (47.601, 2.3, (1.48749, 70.2)),
        (56.986, d31, None),
        (77.448, 11.306, (1.65412, 39.7)),
        (-481.206, d33, None),
        (-35.0, 1.8, (1.4971, 81.6)),
        (-115.109, d35, None),
        (0.0, 1.5, (1.51633, 64.1)),
        (0.0, d37, None),
    ]


def first_order(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == 15:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    full = first_order(table, focal / f_number)
    out[f"f_{position}"] = full.efl
    if position <= 3:
        # Without the plate after surface 35, the paraxial focus is the back focus in air.
        out[f"bf_{position}"] = first_order(table[:35], focal / f_number).bfl
    else:
        # From surface 35 to the focus, with the plate in place.
        out[f"bf_{position}"] = table[34][1] + table[35][1] + full.bfl
print(json.dumps(out))
