# Monochromator for extreme ultraviolet, 0.5 to 10 nm, with a grating of varying line spacing

- lens: US5528364A/table-1
- source: US5528364A
- example: First embodiment, Table I, in text.md
- type: monochromator
- elements: 2
- surfaces: sphere, diffractive, mirror, tilted and decentered
- materials: mirrors only
- configurations: 5
- object: finite
- focal_length_mm: not given
- half_field_deg: not given
- wavelength_um: 0.005
- reading: AI

## Description

An instrument that picks one wavelength out of the light of a synchrotron, by the University of
California. A large spherical mirror, hit at only 2 degrees to its surface, sends the light
converging onto a plane grating. The spacing of the 2400 lines per mm changes along the grating, so
that every wavelength from 0.5 to 10 nm is sharp at the same fixed exit slit while the grating turns
and a plane mirror moves.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface. The axes do not
  turn around at a mirror, so after a mirror the light can run against z.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.
- The slits and the lines of the grating run along x. The spectrum lies along y.
- Diffractive surface: it adds the optical path λ (C1 y + C2 y² + C3 y³ + C4 y⁴), with the
  wavelength λ of the position. The patent prints N = (w + n20 w²/2 + n30 w³/2 + n40 w⁴/8) / d for
  the number of the line at the place w, with d = 1/2400 mm.
- The angles `a` and `b` follow from the printed half deviation K and the wavelength: a + b = 2 K in
  size, sin a - sin b = λ/d.

## System

- Object at a distance of 18000 from surface 1.
- Stop: surface 5.
- Numerical aperture at the object 0.0001.
- Half field: 0 degrees.
- Wavelengths: see the table.
- Image: surface 7, plane.

| position | wavelength | a | b | d6 |
|---|---|---|---|---|
| 1 | 0.0005 | 88.97763 | 87.01237 | 2046.663 |
| 2 | 0.0025 | 87.68241 | 83.30559 | 2048.575 |
| 3 | 0.005 | 86.51771 | 80.45429 | 2049.258 |
| 4 | 0.0075 | 85.77951 | 78.31849 | 2049.682 |
| 5 | 0.01 | 84.66514 | 76.32886 | 2050.31 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  | to the normal of the mirror |
| 2 | sphere | -155700 | 0 | mirror | spherical mirror SM, light at 88 degrees to the normal |
| 3 | coordinate break |  | -200 |  |  |
| 4 | coordinate break |  | 0 |  | turn of the grating |
| 5 | diffractive | infinity | 0 | mirror | plane grating PG, line spacing changes along y |
| 6 | coordinate break |  | d6 |  |  |
| 7 | sphere | infinity |  |  | image, exit slit EX |

Terms of the grating (lines counted from its middle, in 1/mm, 1/mm² and so on):

| surface | C1 | C2 | C3 | C4 |
|---|---|---|---|---|
| 5 | 2400 | -1.218521 | 0.0006512686 | -3.5244E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 88 | 0 | 0 | decenter first |
| 3 | 0 | 0 | 88 | 0 | 0 | decenter first |
| 4 | 0 | 0 | a | 0 | 0 | decenter first |
| 6 | 0 | 0 | b | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus_1 | distance from the grating to the focus in the plane of the spectrum (y) | position 1, narrow beam | 2046.663 | mm | 10 | printed | Table I, text.md: D' + r' |
| focus_2 | distance from the grating to the focus in the plane of the spectrum (y) | position 2, narrow beam | 2048.575 | mm | 10 | printed | Table I, text.md: D' + r' |
| focus_3 | distance from the grating to the focus in the plane of the spectrum (y) | position 3, narrow beam | 2049.258 | mm | 10 | printed | Table I, text.md: D' + r' |
| focus_4 | distance from the grating to the focus in the plane of the spectrum (y) | position 4, narrow beam | 2049.682 | mm | 11 | printed | Table I, text.md: D' + r' |
| focus_5 | distance from the grating to the focus in the plane of the spectrum (y) | position 5, narrow beam | 2050.31 | mm | 10 | printed | Table I, text.md: D' + r' |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The plane mirror PM only turns the light and is left out; the distances are the sums that the
  patent prints (D' + r').
- The table of the patent gives the wavelengths as 5 to 100 under the heading nm; the text says 0.5
  to 10 nm, and only that fits the angles.
- The patent does not say from which side the lines are counted. Only one side makes the light sharp
  at the exit slit for all five wavelengths; it is the one given here.
- Ray trace in the plane of the spectrum: the light of one point of the entrance slit is 0.036,
  0.018, 0.014, 0.038, 0.011 mm wide at the exit slit at the five wavelengths; the beam then covers
  up to 99 mm of the grating to each side.
- The patent also describes the same systems with entrance and exit exchanged (figures 3 and 4).
- The table was read by an AI from the text of the patent and traced before it was taken.
