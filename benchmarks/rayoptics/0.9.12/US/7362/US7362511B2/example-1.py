"""US7362511B2/example-1: zoom lens, 12 elements, 160 to 400 mm, f/10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d9, d14, d19
    1: (160.0, 10.0, 7.93665, 26.99758, 23.06375),
    2: (250.0, 10.0, 32.04363, 19.05768, 6.89668),
    3: (400.0, 10.0, 47.6262, 5.9635, 4.40828),
}


def rows(d9, d14, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (150.0, 1.0, None),  # 1: stop
        (144.041, 5.0, 1.56907),
        (-75.914, 2.0, 1.749501),
        (-160.021, 4.0, None),
        (0.0, 20.0, 1.568829),  # 5
        (0.0, 34.0, None),
        (36.778, 4.0, 1.733997),
        (79.903, 3.0, 1.670029),
        (29.228, d9, None),
        (-77.868, 4.0, 1.84666),  # 10
        (-21.196, 1.6, 1.772499),
        (92.003, 1.6, None),
        (-43.784, 1.6, 1.772499),
        (-681.87, d14, None),
        (-539.34, 5.5, 1.49782),  # 15
        (-44.695, 0.5, None),
        (227.139, 6.5, 1.49782),
        (-44.475, 3.0, 1.79504),
        (-101.826, d19, None),
        (80.772, 5.5, 1.49782),  # 20
        (-416.004, 30.0, None),
        (-200.049, 3.0, 1.5168),
        (-738.15, 107.8959, None),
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
