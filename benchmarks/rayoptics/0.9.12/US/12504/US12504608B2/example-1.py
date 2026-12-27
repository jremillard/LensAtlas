"""US12504608B2/example-1: zoom lens, 9 elements, 15.36 to 43.1 mm, f/3.6 to 6.44. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d4, d12, d14, d16
    1: (15.36, 3.6, 27.55, 1.0, 8.81, 1.2),
    2: (29.82, 5.1, 8.81, 2.08, 7.73, 12.44),
    3: (43.1, 6.44, 2.88, 2.5, 7.31, 23.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, -1.60955e-05, 9.84373e-09, -4.92746e-09, 0.0, 0.0),
    15: (0.0, -8.27348e-04, 3.81277e-06, -1.90156e-07, 0.0, 0.0),
    16: (0.0, -6.32281e-04, 5.39691e-06, -1.06321e-07, 5.46165e-10, 2.8729e-12),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-221.703, 1.5, (1.72916, 54.7)),  # 1
        (16.954, 6.4, None),
        (19.0, 2.25, (1.86966, 20)),
        (23.218, d4, None),
        (81.919, 1.76, (1.48749, 70.2)),  # 5
        (-38.105, 0.8, None),
        (14.108, 2.23, (1.7725, 49.6)),
        (-2156.21, 0.8, (1.84666, 23.9)),
        (26.439, 2.79, None),
        (0.0, 1.58, None),  # 10: stop
        (18.076, 1.51, (1.52996, 55.8)),
        (46.213, d12, None),
        (118.68, 0.69, (1.6398, 34.5)),
        (23.627, d14, None),
        (-59.048, 1.8, (1.52996, 55.8)),  # 15
        (531.466, d16, None),
        (-49.248, 3.24, (1.63854, 55.4)),
        (-24.671, 9.14, None),
        (0.0, 1.24, (1.51633, 64.1)),
        (0.0, 0.5, None),  # 20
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
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
print(json.dumps(out))
