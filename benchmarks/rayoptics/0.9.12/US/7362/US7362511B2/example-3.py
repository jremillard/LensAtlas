"""US7362511B2/example-3: zoom lens, 12 elements, 160 to 400 mm, f/10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d7, d12, d17
    1: (160.0, 10.0, 7.93531, 26.78329, 23.30197),
    2: (250.0, 10.0, 31.71283, 18.89774, 7.41),
    3: (400.0, 10.0, 47.12635, 5.88585, 5.00838),
}


def rows(d7, d12, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (150.0, 1.0, None),  # 1: stop
        (144.041, 4.5, 1.56907),
        (-75.627, 2.5, 1.7495),
        (-160.021, 53.0, None),
        (38.488, 4.0, 1.734),  # 5
        (110.92, 3.0, 1.67003),
        (30.32, d7, None),
        (-54.218, 4.0, 1.84666),
        (-19.0995, 1.6, 1.7725),
        (100.069, 1.6, None),  # 10
        (-42.821, 1.6, 1.7725),
        (-157.1661, d12, None),
        (6579.0, 5.5, 1.49782),
        (-47.914, 0.5, None),
        (336.83, 6.5, 1.49782),  # 15
        (-42.799, 3.0, 1.79504),
        (-93.294, d17, None),
        (104.482, 5.0, 1.49782),
        (-196.418, 27.5, None),
        (-104.482, 3.0, 1.5168),  # 20
        (-154.71, 113.1033, None),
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
