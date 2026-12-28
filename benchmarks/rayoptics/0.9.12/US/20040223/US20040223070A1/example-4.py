"""US20040223070A1/example-4: zoom lens, 9 elements, 28.9 to 101.35 mm, f/3.95 to 5.85. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d14, d18, d20
    1: (28.9, 3.95, 3.39, 19.23, 7.25, 0.83, 38.3865),
    2: (50.07, None, 13.42, 10.24, 3.27, 13.15, 38.3928),
    3: (101.35, 5.85, 33.36, 2.62, 0.79, 25.24, 38.373),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    18: (-2.18133, 5.67081e-05, 3.13412e-07, -4.03611e-10, 2.29649e-12),
}  # fmt: skip


def rows(d3, d9, d14, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.383, 7.43, (1.696797, 55.5)),  # 1
        (-157.062, 1.8, (1.84666, 23.9)),
        (496.755, d3, None),
        (204.758, 1.4, (1.743198, 49.3)),
        (14.813, 5.47, None),  # 5
        (-57.982, 1.1, (1.712995, 53.9)),
        (30.458, 0.12, None),
        (23.898, 3.39, (1.84666, 23.9)),
        (507.665, d9, None),
        (0.0, 0.4, None),  # 10: stop
        (36.033, 2.42, (1.696797, 55.5)),
        (-66.055, 0.42, None),
        (-33.405, 1.0, (1.84666, 23.9)),
        (-258.92, d14, None),
        (18.494, 3.74, (1.48749, 70.2)),  # 15
        (-61.289, 9.58, None),
        (-27.49, 1.8, (1.58306, 30.2)),
        (-47.017, d18, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, d20, None),  # 20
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


# Where the F-number is not given, 4 is used. No result depends on it.
out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / (f_number or 4))
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
