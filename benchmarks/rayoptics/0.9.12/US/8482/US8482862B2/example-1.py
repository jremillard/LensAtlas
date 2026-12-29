"""US8482862B2/example-1: microscope zoom lens, 16 elements, 50.4 to 1260 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # entrance pupil diameter, d5, d11, d12, d17
    1: (3.03432, 2.4981, 57.5693, 66.314, 2.999),
    2: (13.485, 45.3527, 14.7147, 39.6074, 29.7057),
    3: (25.1698, 57.1127, 2.9547, 2.9856, 66.3274),
}


def rows(d5, d11, d12, d17):
    """Radius (0 is flat), thickness, index."""
    return [
        (287.56, 1.4, 1.83481),  # 1
        (51.303, 3.5, 1.49782),
        (-170.2215, 0.15, None),
        (49.6124, 3.1, 1.5924),
        (0.0, d5, None),  # 5
        (-89.0973, 1.0, 1.90265),
        (24.8006, 1.9, None),
        (-37.0305, 1.8, 1.49782),
        (22.2208, 3.3, 1.738),
        (-22.2208, 1.0, 1.729157),  # 10
        (0.0, d11, None),
        (0.0, d12, None),
        (84.9551, 3.6, 1.49782),
        (-84.9551, 0.15, None),
        (56.4259, 1.3, 1.720467),  # 15
        (26.564, 3.1, 1.49782),
        (-143.7045, d17, None),
        (-105.2698, 1.4, 1.49782),
        (105.2698, 0.3, None),
        (18.7056, 3.7, 1.5927),  # 20
        (-204.547, 1.4, 1.83481),
        (19.6043, 7.0, 1.48749),
        (19.5959, 7.0, None),
        (212.0, 3.0, 1.49782),
        (-65.1, 2.0, 1.57501),  # 25
        (-150.0, 2.0, None),
        (0.0, 22.0, 1.56883),
        (0.0, 183.62535, None),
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
