"""US8917454B2/example-5: zoom lens, 5 elements, 6.99 to 26.37 mm, f/4.21 to 7.57. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d11
    1: (6.99, 4.21, 26.29, 2.99),
    2: (26.37, 7.57, 1.61, 20.25),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-2.6459038, 2.5104129e-03, -7.0415771e-04, 1.5823497e-04, 2.7559544e-05, -1.581334e-05, -1.592893e-06, 7.3272048e-07, 2.4298729e-08, -1.7329718e-08, 1.0647408e-09),
    2: (-0.1758076, 1.415137e-04, 2.0624822e-03, -1.1145733e-03, 4.0254908e-04, -7.1962375e-05, -2.352039e-06, 8.5240067e-07, 7.0859091e-08, 1.9252959e-08, -4.6691124e-09),
    4: (-1.2421523, 6.0020392e-04, -1.3892203e-03, 6.0734239e-04, -1.3050292e-04, -1.6197665e-06, 3.9762768e-06, -2.5073482e-08, -4.3710629e-08, -1.2493929e-08, 1.8655152e-09),
    6: (-5.9011996, -4.418018e-04, 3.9146992e-03, -1.1975769e-03, 2.7882909e-04, 3.3116823e-05, -8.8658298e-06, -1.131212e-05, 2.7057187e-06, 0.0, 0.0),
    8: (-0.1791142, 2.942967e-05, 1.3812829e-05, 1.014036e-03, -4.226167e-04, -1.3097041e-04, 1.2648641e-05, 3.8610882e-05, -7.824584e-06, 0.0, 0.0),
    9: (-1.8011883, -4.1561541e-04, 2.0555216e-03, 5.0218416e-04, -4.9280593e-04, -4.9799282e-05, 2.7168745e-05, 1.8776885e-05, -2.3382397e-06, 0.0, 0.0),
    10: (-2.4343674, 1.1718057e-03, -8.5544121e-04, 9.3059624e-05, -1.8515247e-05, -2.3754525e-05, -1.0943947e-05, -2.0169207e-06, 4.895452e-06, 0.0, 0.0),
    11: (-3.0125016, 1.9371283e-03, -1.5553318e-03, 2.0610265e-04, -8.4626843e-06, -2.0399743e-05, -4.9006527e-06, 1.6088504e-06, 1.473252e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (88.9654, 1.5, (1.53389, 56)),  # 1
        (5.6, 2.71, None),
        (11.9711, 1.8, (1.63355, 23.6)),
        (20.9287, d4, None),
        (0.0, 0.4, None),  # 5: stop
        (6.3063, 3.0, (1.53389, 56)),
        (-15.4394, 0.18, None),
        (-31.9798, 1.5, (1.63355, 23.6)),
        (14.48, 3.72, None),
        (-10.1711, 1.35, (1.53389, 56)),  # 10
        (-8.2905, d11, None),
        (0.0, 0.8, (1.5168, 64.2)),
        (0.0, 9.15, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
