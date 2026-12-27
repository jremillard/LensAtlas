"""US7362511B2/example-4: zoom lens, 13 elements, 120 to 360 mm, f/7.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d9, d14, d19
    1: (120.0, 7.5, 8.28583, 27.00298, 34.93334),
    2: (200.0, 7.5, 39.33951, 20.02267, 10.85997),
    3: (360.0, 7.5, 59.60475, 6.14533, 4.47207),
}


def rows(d9, d14, d19):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (130.0, 1.0, None),  # 1: stop
        (144.0, 5.0, 1.56907),
        (-75.912, 2.0, 1.749501),
        (-160.0, 6.0, None),
        (0.0, 20.0, 1.568829),  # 5
        (0.0, 30.0, None),
        (32.8011, 4.0, 1.65844),
        (2823.9336, 2.0, 1.772789),
        (32.203, d9, None),
        (-77.8803, 5.2, 1.84666),  # 10
        (-17.9764, 1.6, 1.796681),
        (80.2323, 2.1, None),
        (-47.2366, 2.0, 1.796681),
        (-1191.1632, d14, None),
        (-386.3066, 7.3, 1.49782),  # 15
        (-42.6991, 0.5, None),
        (472.1876, 9.5, 1.49782),
        (-39.9454, 3.0, 1.79504),
        (-82.0341, d19, None),
        (66.3259, 3.0, 1.787971),  # 20
        (57.5381, 9.2, 1.49782),
        (-217.8017, 20.0, None),
        (-131.5573, 3.0, 1.620409),
        (-259.2192, 94.9469, None),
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
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
