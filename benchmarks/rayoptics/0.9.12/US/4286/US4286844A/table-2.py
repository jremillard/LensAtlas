"""US4286844A/table-2: Nagler wide-field eyepiece with 8 elements. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import RayPkg, trace

D_NM = 587.5618
CROWN, FLINT, LIGHT_FLINT = (1.6204, 60.3), (1.7174, 29.5), (1.6727, 32.2)

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 14.0, None),
    (-45.7, 7.6, CROWN),
    (-12.1, 0.9, FLINT),
    (-23.7, 0.4, None),
    (64.6, 10.1, CROWN),
    (-24.9, 0.9, FLINT),
    (-43.4, 0.4, None),
    (26.1, 0.9, FLINT),
    (19.0, 10.9, CROWN),
    (82.3, 10.8, None),
    (0.0, 26.9, None),
    (-20.8, 0.9, CROWN),
    (16.4, 3.0, LIGHT_FLINT),
    (65.2, -15.2, None),
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=2.0)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=45.0, flds=[0, 35, 45])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if i == 1:
            sm.set_stop()
    opm.update_model()
    return opm


opm = build()
first_order = opm["analysis_results"]["parax_data"].fod


def petzval_radius():
    total, before = 0.0, 1.0
    for ifc, gap in zip(opm["seq_model"].ifcs[1:-1], opm["seq_model"].gaps[1:]):
        after = gap.medium.rindex(D_NM)
        total += (after - before) / (before * after) * ifc.profile_cv
        before = after
    return abs(1 / total)


def astigmatic_difference(fld):
    """Distance along the axis between the two foci, from Coddington's equations."""
    fld.aim_info = trace.aim_chief_ray(opm, fld, D_NM)
    ray = RayPkg(*trace.trace_base(opm, [0.0, 0.0], fld, D_NM))
    sagittal, tangential = trace.trace_coddington_fan(opm, ray, foc=0.0)
    return abs(tangential - sagittal)


fields = opm["optical_spec"]["fov"].fields
print(
    json.dumps(
        {
            "f": first_order.efl,
            "petzval_radius": petzval_radius(),
            "astig_35": float(astigmatic_difference(fields[1])),
            "astig_45": float(astigmatic_difference(fields[2])),
        }
    )
)
