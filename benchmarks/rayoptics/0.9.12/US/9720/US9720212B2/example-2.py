"""US9720212B2/example-2: zoom lens, 10 elements, 10.3 to 17.46 mm, f/3.6 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d7, d11, d13, d19
    1: (10.3, 3.598, 18.2, 2.2, 6.279, 16.160131),
    2: (14.0, 3.798, 7.663, 2.228, 6.251, 20.513255),
    3: (17.46, 4.0, 1.855, 2.262, 6.217, 24.577363),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.275, 4.25436e-05, -1.2806e-07, 2.90672e-10, -2.67812e-13),
    5: (0.0, 4.81249e-05, -1.0206e-06, 5.38838e-09, -1.98595e-11),
    13: (0.0, 8.27487e-05, -3.70385e-06, 1.8969e-07, -4.71357e-09),
    15: (0.0, 1.44962e-04, 1.29064e-07, 3.54513e-09, -3.82904e-11),
}  # fmt: skip


def rows(d7, d11, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (71.1327, 1.8, (1.8042, 46.5)),  # 1
        (15.609, 7.79, None),
        (-166.1898, 1.2, (1.7725, 49.6)),
        (15.0839, 0.15, (1.52421, 51.4)),
        (14.1544, 3.82, None),  # 5
        (23.1992, 6.0, (1.71736, 29.5)),
        (-173.849, d7, None),
        (12.6607, 0.75, (1.91082, 35.3)),
        (7.843, 3.95, (1.58913, 61.2)),
        (-39.7982, 1.0, None),  # 10
        (0.0, d11, None),  # 11: stop
        (-94.1194, 1.0, (1.55332, 71.7)),
        (39.3323, d13, None),
        (29.7065, 4.25, (1.55332, 71.7)),
        (-12.6172, 1.72, None),  # 15
        (-40.902, 0.8, (1.91082, 35.3)),
        (20.5384, 0.6, None),
        (34.1119, 3.12, (1.497, 81.6)),
        (-33.9471, d19, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
