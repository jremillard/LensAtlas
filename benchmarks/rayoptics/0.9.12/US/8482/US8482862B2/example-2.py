"""US8482862B2/example-2: microscope zoom lens, 15 elements, 56 to 1008 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d12, d13, d18
    1: (3.67213, 3.0603, 51.8376, 59.1889, 3.1509),
    2: (14.3562, 41.162, 13.7359, 33.3335, 29.0064),
    3: (23.9259, 51.5094, 3.3885, 3.3893, 58.9505),
}


def rows(d5, d12, d13, d18):
    """Radius (0 is flat), thickness, index."""
    return [
        (1096.3408, 1.5, 1.744),  # 1
        (44.998, 3.7, 1.56907),
        (-140.512, 0.2, None),
        (46.813, 3.0, 1.49782),
        (-5381.3812, d5, None),  # 5
        (-53.7185, 1.5, 1.804),
        (21.8338, 1.1, None),
        (-61.5539, 1.5, 1.804),
        (0.0, 0.2, None),
        (26.409, 3.2, 1.738),  # 10
        (-26.409, 1.0, 1.5924),
        (39.7526, d12, None),
        (0.0, d13, None),
        (117.695, 2.0, 1.56907),
        (-176.2328, 0.2, None),  # 15
        (55.968, 1.5, 1.738),
        (24.995, 3.6, 1.56907),
        (-96.3689, d18, None),
        (-79.4787, 1.5, 1.603001),
        (161.8346, 0.2, None),  # 20
        (19.3029, 2.8, 1.5927),
        (71.514, 4.7, 1.804),
        (18.5019, 7.0, None),
        (212.0, 3.0, 1.49782),
        (-65.1, 2.0, 1.57501),  # 25
        (-150.0, 2.0, None),
        (0.0, 22.0, 1.56883),
        (0.0, 183.6218, None),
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
