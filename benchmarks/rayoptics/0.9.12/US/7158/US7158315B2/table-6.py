"""US7158315B2/table-6: zoom lens, 17 elements, 71.4 to 294 mm, f/4.03 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d20, d31
    1: (71.4, 4.03, 4.92513, 35.77592, 24.34764, 40.005964),
    2: (134.9, 4.61, 37.53918, 21.59232, 24.24866, 51.495525),
    3: (294.0, 5.83, 59.35524, 1.0, 24.69346, 75.009313),
}


def rows(d5, d12, d20, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (110.343, 1.8, (1.721507, 29.23)),  # 1
        (69.3904, 7.9665, (1.496999, 81.54)),
        (-294.8326, 0.2, None),
        (122.8189, 2.685, (1.651597, 58.55)),
        (181.6203, d5, None),  # 5
        (-3611.5709, 1.4, (1.756998, 47.82)),
        (49.7266, 0.4871, None),
        (57.7644, 5.3831, (1.84666, 23.78)),
        (-42.0999, 1.4, (1.620041, 36.26)),
        (53.1079, 4.0773, None),  # 10
        (-38.0886, 1.4, (1.800999, 34.97)),
        (-502.7476, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (97.5978, 3.6622, (1.651597, 58.55)),
        (-81.83, 0.2, None),  # 15
        (48.0953, 4.9666, (1.496999, 81.54)),
        (-62.0949, 1.4, (1.800999, 34.97)),
        (268.7785, 0.2, None),
        (38.8902, 3.2836, (1.696797, 55.53)),
        (54.2852, d20, None),  # 20
        (78.0173, 2.0, (1.84666, 23.78)),
        (24.6186, 3.7355, (1.51633, 64.14)),
        (-185.346, 3.0, None),
        (176.2975, 4.6442, (1.740769, 27.79)),
        (-25.6263, 0.2072, None),  # 25
        (-25.4689, 1.4, (1.806098, 40.92)),
        (35.9916, 3.3747, None),
        (32.3977, 4.1609, (1.698947, 30.13)),
        (-160.3892, 4.5174, None),
        (-28.3572, 1.4, (1.58913, 61.13)),  # 30
        (-96.5409, d31, None),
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
        sm.add_surface([radius, thickness, *(glass or ())])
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
