"""US7362511B2/example-2: zoom lens, 12 elements, 160 to 400 mm, f/10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d9, d14, d19
    1: (160.0, 10.0, 7.99422, 22.28842, 50.69339),
    2: (250.0, 10.0, 45.88377, 16.18228, 18.90998),
    3: (400.0, 10.0, 70.94166, 6.0235, 4.01087),
}


def rows(d9, d14, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (150.0, 1.0, None),  # 1: stop
        (144.041, 5.0, 1.56907),
        (-75.914, 2.0, 1.749501),
        (-160.0, 5.0, None),
        (0.0, 20.0, 1.568829),  # 5
        (0.0, 33.0, None),
        (93.8169, 4.0, 1.670029),
        (-69.4133, 3.0, 1.733997),
        (73.5007, d9, None),
        (-157.2904, 4.5, 1.755199),  # 10
        (-21.7924, 1.6, 1.696797),
        (64.5076, 2.0, None),
        (-50.3485, 1.6, 1.696797),
        (308.8663, d14, None),
        (-159.219, 4.5, 1.620411),  # 15
        (-49.5195, 0.5, None),
        (71.2121, 8.0, 1.56907),
        (-45.5487, 3.0, 1.79504),
        (-388.5613, d19, None),
        (140.9733, 6.0, 1.56907),  # 20
        (-99.0712, 27.0, None),
        (-58.3631, 3.0, 1.5168),
        (-111.1167, 105.3382, None),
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
